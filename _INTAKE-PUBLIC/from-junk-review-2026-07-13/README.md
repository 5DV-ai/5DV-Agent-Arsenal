# Intake: salvage from the Research Lab junk-review quarantine (2026-07-13)

Component payloads recovered from the former `5DV_Research_Lab/_QUARANTINE-JUNK-REVIEW-DO-NOT-DELETE/`
during Al's sort-and-delete directive. **Hash-verified NOT already in the Arsenal** (normalized-SHA-1
coverage check came back ~0–1% — the Phase-2 mining never actually ingested these payloads).
Salvage manifest: `5DV_Research_Lab/_meta/junk-review-salvage-manifest-2026-07-13.json`.

Process per the operating guide §4 (strip foreign packaging → dedup → explode/keep → classify →
regenerate catalog). Not yet processed — this folder is the landing, step 1.

| Folder | Source (public, re-obtainable) | What |
|---|---|---|
| `tons-of-skills/` | jeremylongshore/claude-code-plugins-plus-skills v4.33.0 | `plugins/`: ~431 plugins / ~2,754 skills organized by category (~90 MB, 13k files); `templates/`: plugin scaffolding templates. Two bundled 18 MB `bin/kobiton` compiled CLIs already stripped (law §4). Expect heavy `.claude-plugin`/`plugin.json` packaging to strip, and `.codex/` twin dirs (harness translations) to dedup. |
| `ecc/` | affaan-m/ECC @ 2bc924f | the ECC harness-OS component payload: `.claude`, `.cursor` (50 rules), `.kiro` (103 agents/specs), `.opencode` (81), other harness dirs, `rules/` (114 by-language), hooks, contexts, examples, scaffolds, schemas, plus root `AGENTS.md`/`CLAUDE.md`/`RULES.md`/`SOUL.md`. Harness-agnostic dedup will collapse the translations. |
| `cc-marketplace-collection-10/` | unidentified claude-code marketplace collection ("decontruct-10") | ~130 small plugins + CLAUDE.md templates, contexts, examples, `install.sh` (strip). |
| `awesome-copilot/` | github/awesome-copilot | `extensions/` (sample extension apps), `workflows/` (8 agentic workflow defs — candidate 5DV-Workflowz seeds), `docs/` (format documentation for agents/hooks/instructions). |

The knowledge/docs halves of these sources went to the Research Lab (ECC guides + English docs,
plugin-building notebook tutorials, copilot SDK cookbook). Everything else was deleted per Al's
directive — deletion manifest at `5DV_Research_Lab/_archive/junk-review-deleted-2026-07-13-manifest.txt`.
