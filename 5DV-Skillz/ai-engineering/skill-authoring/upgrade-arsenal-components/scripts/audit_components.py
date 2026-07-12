#!/usr/bin/env python3
"""Produce a deterministic static-readiness baseline for Arsenal SKILL.md files."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Iterable


TRIGGER_RE = re.compile(r"\b(use when|when (?:the|a|an|you|users?|codex|claude)|trigger(?:s|ed)? when)\b", re.I)
WORKFLOW_RE = re.compile(r"^##+\s+(workflow|instructions?|process|procedure|steps?|quick start)\b", re.I | re.M)
OUTPUT_RE = re.compile(r"^##+\s+(outputs?|deliverables?|report|completion|definition of done)\b", re.I | re.M)
FAILURE_RE = re.compile(r"^##+\s+(limitations?|failure|error handling|safety|guardrails?|stop conditions?)\b", re.I | re.M)
VERIFY_RE = re.compile(r"\b(test(?:ing|ed)?|validat(?:e|ion)|verif(?:y|ication)|evals?|check(?:s|ed)?)\b", re.I)
EXAMPLE_RE = re.compile(r"^##+\s+examples?\b|\bexample:\s", re.I | re.M)
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|replace this|placeholder)\b|\[TODO", re.I)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
MANUAL_REVIEW_PATTERNS = {
    "instruction override text": re.compile(r"ignore (?:all |any )?previous instructions", re.I),
    "download piped to shell": re.compile(r"(?:curl|wget)[^\n|]*\|\s*(?:sh|bash|zsh|powershell|pwsh)\b", re.I),
    "dynamic execution": re.compile(r"\b(?:eval|exec)\s*\(", re.I),
    "credential-path reference": re.compile(r"(?:\.ssh[/\\]|id_rsa|id_ed25519|\.env\b|api[_-]?key)", re.I),
}


def repo_root() -> Path:
    return Path(__file__).resolve().parents[5]


def scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def split_frontmatter(text: str) -> tuple[dict[str, str], str, list[str]]:
    lines = text.splitlines()
    errors: list[str] = []
    if not lines or lines[0].strip() != "---":
        return {}, text, ["missing YAML frontmatter"]
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}, text, ["unclosed YAML frontmatter"]

    data: dict[str, str] = {}
    i = 1
    while i < end:
        line = lines[i]
        match = re.match(r"^([A-Za-z0-9_-]+):(?:\s*(.*))?$", line)
        if not match:
            i += 1
            continue
        key, value = match.group(1), match.group(2) or ""
        if value in {"|", ">"}:
            block: list[str] = []
            i += 1
            while i < end and (not lines[i].strip() or lines[i].startswith((" ", "\t"))):
                block.append(lines[i].strip())
                i += 1
            data[key] = " ".join(part for part in block if part)
            continue
        data[key] = scalar(value)
        i += 1
    return data, "\n".join(lines[end + 1 :]), errors


def relative_link_errors(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    for raw in LINK_RE.findall(text):
        target = raw.strip().split("#", 1)[0].strip().strip("<>")
        if not target or re.match(r"^(?:https?://|mailto:|#)", target, re.I):
            continue
        target = target.replace("%20", " ")
        if not (path.parent / target).exists():
            errors.append(f"broken relative link: {raw}")
    return sorted(set(errors))


def mask_fenced_blocks(text: str) -> str:
    """Blank fenced-code content so example commands do not look like document headings."""
    masked: list[str] = []
    fence: str | None = None
    for line in text.splitlines():
        marker = re.match(r"^\s*(```+|~~~+)", line)
        if marker:
            token = marker.group(1)[0]
            fence = None if fence == token else token if fence is None else fence
            masked.append("")
        else:
            masked.append("") if fence else masked.append(line)
    return "\n".join(masked)


def score_skill(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8", errors="replace")
    frontmatter, body, errors = split_frontmatter(text)
    prose = mask_fenced_blocks(body)
    checks: list[tuple[str, int, bool]] = []
    name = frontmatter.get("name", "").strip()
    description = frontmatter.get("description", "").strip()
    link_errors = relative_link_errors(path, body)

    checks.extend(
        [
            ("valid frontmatter", 10, not errors),
            ("valid name", 10, bool(name and re.fullmatch(r"[a-z0-9-]{1,64}", name))),
            ("name matches folder", 5, bool(name and name == path.parent.name)),
            ("description present", 10, bool(description)),
            ("description has invocation conditions", 10, bool(TRIGGER_RE.search(description))),
            ("single H1 title", 5, len(re.findall(r"^#\s+\S", prose, re.M)) == 1),
            ("actionable workflow", 10, bool(WORKFLOW_RE.search(prose))),
            ("output or completion contract", 5, bool(OUTPUT_RE.search(prose))),
            ("failure or limitation guidance", 5, bool(FAILURE_RE.search(prose))),
            ("verification guidance", 10, bool(VERIFY_RE.search(prose))),
            ("concrete example", 5, bool(EXAMPLE_RE.search(prose))),
            ("progressive disclosure", 5, len(body.splitlines()) <= 500),
            ("no template placeholders", 5, not PLACEHOLDER_RE.search(text)),
            ("relative links resolve", 10, not link_errors),
        ]
    )
    points = sum(weight for _, weight, passed in checks if passed)
    possible = sum(weight for _, weight, _ in checks)
    score = round(points / possible * 100)
    missing = [label for label, _, passed in checks if not passed]
    flags = [label for label, pattern in MANUAL_REVIEW_PATTERNS.items() if pattern.search(text)]
    if link_errors:
        missing.extend(link_errors)
    return {
        "path": path.as_posix(),
        "name": name or None,
        "score": score,
        "band": "ready" if score >= 90 else "solid" if score >= 75 else "average" if score >= 55 else "weak" if score >= 30 else "unsafe-or-broken-candidate",
        "lines": len(text.splitlines()),
        "missing": missing,
        "manual_review_flags": flags,
    }


def iter_skills(targets: Iterable[str]) -> Iterable[Path]:
    root = repo_root()
    seen: set[Path] = set()
    for value in targets:
        target = Path(value)
        if not target.is_absolute():
            target = root / target
        candidates = [target] if target.name == "SKILL.md" and target.is_file() else target.rglob("SKILL.md") if target.exists() else []
        for path in candidates:
            resolved = path.resolve()
            if resolved not in seen:
                seen.add(resolved)
                yield path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="*", default=["5DV-Skillz"], help="Skill file or directory paths, relative to the Arsenal root")
    parser.add_argument("--all", action="store_true", help="Print every result instead of average-or-lower results")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--limit", type=int, default=100)
    args = parser.parse_args()

    results = sorted((score_skill(path) for path in iter_skills(args.targets)), key=lambda item: (item["score"], item["path"]))
    visible = results if args.all else [item for item in results if item["score"] <= 74]
    visible = visible[: max(args.limit, 0)]
    summary = {
        "scanned": len(results),
        "ready": sum(item["band"] == "ready" for item in results),
        "solid": sum(item["band"] == "solid" for item in results),
        "average": sum(item["band"] == "average" for item in results),
        "weak": sum(item["band"] == "weak" for item in results),
        "unsafe_or_broken_candidate": sum(item["band"] == "unsafe-or-broken-candidate" for item in results),
    }
    if args.format == "json":
        print(json.dumps({"summary": summary, "results": visible}, indent=2))
        return 0

    print("summary:", " ".join(f"{key}={value}" for key, value in summary.items()))
    for item in visible:
        print(f"{item['score']:3} {item['band']:<26} {item['path']}")
        if item["missing"]:
            print("    gaps:", "; ".join(item["missing"]))
        if item["manual_review_flags"]:
            print("    review:", "; ".join(item["manual_review_flags"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
