#!/usr/bin/env python3
"""
5DV Agent Arsenal — component grader.

Grades every component in _catalog/catalog.json by statically scoring its primary
document (SKILL.md, the component's own .md file, or its README). Uses the bands
from _5DV-COMPONENT-QUALITY-STANDARD.md plus a simple letter:

  A = ready (90-100)   B = solid (75-89)   C = average (55-74)
  D = weak (30-54)     F = unsafe-or-broken candidate (0-29)
  U = ungraded (no markdown doc to score)

Outputs:
  _catalog/grades.json   machine-readable {id: grade} map (consumed by build_catalog.py)
  _5DV-GRADES.md         human-readable summary + upgrade worklist

Deterministic; scores prove structure and self-description, not runtime behavior.
Run:  python _catalog/grade_components.py   then   python _catalog/build_catalog.py
"""
import os, re, json
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, "_catalog", "catalog.json")
GRADES = os.path.join(ROOT, "_catalog", "grades.json")
REPORT = os.path.join(ROOT, "_5DV-GRADES.md")

TRIGGER_RE = re.compile(r"\b(use when|use this|when (?:the|a|an|you|users?|codex|claude)|trigger(?:s|ed)? when)\b", re.I)
WORKFLOW_RE = re.compile(r"^##+\s+(workflow|instructions?|process|procedure|steps?|quick start|usage|how to|setup|getting started)\b", re.I | re.M)
OUTPUT_RE = re.compile(r"^##+\s+(outputs?|deliverables?|report|completion|definition of done|results?)\b", re.I | re.M)
FAILURE_RE = re.compile(r"^##+\s+(limitations?|failure|error handling|safety|guardrails?|stop conditions?|troubleshooting|caveats?)\b", re.I | re.M)
VERIFY_RE = re.compile(r"\b(test(?:ing|ed)?|validat(?:e|ion)|verif(?:y|ication)|evals?|check(?:s|ed)?)\b", re.I)
EXAMPLE_RE = re.compile(r"^##+\s+examples?\b|\bexample:\s|^```", re.I | re.M)
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|replace this|placeholder)\b|\[TODO", re.I)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

BAND_LETTER = {"ready": "A", "solid": "B", "average": "C", "weak": "D",
               "unsafe-or-broken-candidate": "F", "ungraded": "U"}

def band(score):
    return ("ready" if score >= 90 else "solid" if score >= 75 else
            "average" if score >= 55 else "weak" if score >= 30 else
            "unsafe-or-broken-candidate")

def split_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, False
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}, text, False
    data = {}
    for line in lines[1:end]:
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            data[m.group(1)] = m.group(2).strip().strip("\"'")
    return data, "\n".join(lines[end + 1:]), True

def mask_fences(text):
    out, fence = [], False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            fence = not fence
            out.append("")
        else:
            out.append("" if fence else line)
    return "\n".join(out)

def broken_links(path, text):
    errs = []
    for raw in LINK_RE.findall(text):
        target = raw.strip().split("#", 1)[0].strip().strip("<>")
        if not target or re.match(r"^(?:https?://|mailto:|#)", target, re.I):
            continue
        if not os.path.exists(os.path.join(os.path.dirname(path), target.replace("%20", " "))):
            errs.append(raw)
    return sorted(set(errs))

def score_doc(path, is_skill):
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    fm, body, has_fm = split_frontmatter(text)
    prose = mask_fences(body)
    name = fm.get("name", "")
    desc = fm.get("description", "")
    links = broken_links(path, body)
    checks = [
        ("clear title", 10, bool(re.search(r"^#\s+\S", prose, re.M)) or bool(name)),
        ("description or purpose", 15, bool(desc) or bool(re.search(r"^[^#\s].{30,}", prose, re.M))),
        ("invocation/trigger conditions", 10, bool(TRIGGER_RE.search(desc) or TRIGGER_RE.search(prose[:1500]))),
        ("actionable workflow/usage", 15, bool(WORKFLOW_RE.search(prose))),
        ("output or completion contract", 10, bool(OUTPUT_RE.search(prose))),
        ("failure/limitation guidance", 10, bool(FAILURE_RE.search(prose))),
        ("verification guidance", 10, bool(VERIFY_RE.search(prose))),
        ("concrete example", 5, bool(EXAMPLE_RE.search(body))),
        ("reasonable length", 5, 10 <= len(text.splitlines()) <= 800),
        ("no template placeholders", 5, not PLACEHOLDER_RE.search(text)),
        ("relative links resolve", 5, not links),
    ]
    if is_skill:
        checks += [
            ("valid frontmatter", 5, has_fm),
            ("valid skill name", 5, bool(re.fullmatch(r"[a-z0-9-]{1,64}", name or ""))),
        ]
    points = sum(w for _, w, ok in checks if ok)
    possible = sum(w for _, w, _ in checks)
    score = round(points / possible * 100)
    return {"score": score, "gaps": [label for label, _, ok in checks if not ok]}

def primary_doc(comp):
    p = os.path.join(ROOT, comp["path"])
    if os.path.isfile(p):
        return p if p.endswith(".md") else None
    for cand in ("SKILL.md", "README.md", "readme.md", "_ORIGIN_README.md"):
        fp = os.path.join(p, cand)
        if os.path.isfile(fp):
            return fp
    return None

def main():
    catalog = json.load(open(CATALOG, encoding="utf-8"))
    grades, by_band = {}, Counter()
    for comp in catalog["components"]:
        doc = primary_doc(comp)
        if doc is None:
            grades[comp["id"]] = {"letter": "U", "band": "ungraded", "score": None, "doc": None}
            by_band["ungraded"] += 1
            continue
        result = score_doc(doc, os.path.basename(doc) == "SKILL.md")
        b = band(result["score"])
        by_band[b] += 1
        grades[comp["id"]] = {"letter": BAND_LETTER[b], "band": b, "score": result["score"],
                              "doc": os.path.relpath(doc, ROOT).replace("\\", "/"),
                              "gaps": result["gaps"]}
    json.dump({"schema": "5dv-grades/1", "total": len(grades),
               "by_band": dict(by_band), "grades": grades},
              open(GRADES, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

    # ---- human-readable report ----
    graded = [(cid, g) for cid, g in grades.items() if g["score"] is not None]
    graded.sort(key=lambda x: (x[1]["score"], x[0]))
    total = len(grades)
    lines = [
        "# 5DV Arsenal Grades",
        "",
        "Static quality grades for every cataloged component, per `_5DV-COMPONENT-QUALITY-STANDARD.md`.",
        "Grades measure documentation/structure quality, **not** runtime behavior. Regenerate with:",
        "`python _catalog/grade_components.py && python _catalog/build_catalog.py`",
        "",
        "| Letter | Band | Meaning |",
        "|---|---|---|",
        "| A | ready (90-100) | Reuse after environment checks |",
        "| B | solid (75-89) | Useful; limited gaps |",
        "| C | average (55-74) | Works, but has execution/verification gaps — default upgrade pool |",
        "| D | weak (30-54) | Incomplete or hard to validate — repair before relying on it |",
        "| F | unsafe/broken candidate (0-29) | Do not use until investigated |",
        "| U | ungraded | No markdown doc to score |",
        "",
        "## Distribution",
        "",
        "| Band | Count | Share |",
        "|---|---|---|",
    ]
    for b in ("ready", "solid", "average", "weak", "unsafe-or-broken-candidate", "ungraded"):
        n = by_band.get(b, 0)
        lines.append(f"| {BAND_LETTER[b]} ({b}) | {n} | {n / total * 100:.1f}% |")
    lines += ["", "## Worst 50 (upgrade first)", "",
              "| Grade | Score | Component | Doc |", "|---|---|---|---|"]
    for cid, g in graded[:50]:
        lines.append(f"| {g['letter']} | {g['score']} | `{cid}` | {g['doc']} |")
    lines.append("")
    open(REPORT, "w", encoding="utf-8", newline="\n").write("\n".join(lines))

    print(f"graded {total} components:", dict(by_band))
    print(f"wrote {os.path.relpath(GRADES, ROOT)} and {os.path.relpath(REPORT, ROOT)}")

if __name__ == "__main__":
    main()
