# 5DV-Rulez

Reusable engineering **rules / instructions / conventions** an agent loads to constrain how it works — coding standards, framework rules, safety guardrails, book-distilled design wisdom, and brand design systems.

Organized per the ratified **Vocation → Occupation → Job** standard (`../_5DV-ORGANIZATION-STANDARD.md`), exactly 3 levels deep: `<vocation>/<occupation>/<rule>`. The leaf is the Job — a single rule file (`.md`/`.mdc`/`.instructions.md`), a book-distillation folder, or a coherent rule collection.

**483 rules** across 8 vocations (reorg 2026-07-10).

## Distribution

| Vocation | Rules | Top occupations |
|---|---:|---|
| software-engineering | 336 | frontend-web (107) · languages (80) · testing-qa (28) · code-quality (24) · dev-workflow (20) · backend-api (17) · mobile (16) |
| ai-engineering | 41 | mcp-development (14) · github-copilot (8) · agent-development (5) |
| cloud-infrastructure | 40 | platform-engineering (16) · azure (9) · devops-cicd (7) · networking-homelab (5) |
| business-operations | 22 | enterprise-workflows (16, Power Platform/PCF) · salesforce (3) |
| data-analytics | 17 | databases (8) · analytics-bi (5) · data-engineering (4) |
| productivity-knowledge | 14 | documentation (10) · project-management (2) |
| creative-media | 8 | graphics-3d (5) · design-ux (3, incl. `design-md-brand-systems`) |
| security-compliance | 5 | application-security (3) · ai-agent-security · security-operations |

## Conventions

- **lowercase-kebab-case** leaf names; format-marker extensions preserved (`.instructions.md`, `.mdc`).
- Same-name / different-content rules from different sources kept in-tree with a `--<source>` provenance suffix (`cursor`, `copilot`, `cct`, `cct02`, `root`, `book`, `collection`).
- Content-identical duplicates deduped on a normalized SHA-1 of the rule body.
- Book distillations (Clean Code, Refactoring, DDD, …) each stay as **one Job folder** with their `.md`/`.mini.md`/`.nano.md` variants intact.
- `design-md-brand-systems` (74 brand `DESIGN.md` files) is **one Job** under `creative-media/design-ux` — a brand-design-system reference collection, not 74 separate leaves.

## Housekeeping

- `_meta/rulez-reorg-manifest.json` + `_meta/undo-rulez-reorg.py` — full move log and reversal for the 2026-07-10 reorg.
- `_meta/machinery/` — the books-ai-rules build workbench (`_rule-workbench`, `docs`, `books-ai-rules.png`), not rules themselves.
- Emptied provenance shells and cursor-rule check scripts quarantined in `../delete-me/rulez-reorg-leftover/` (nothing deleted).

## Notes

- **Precision sweep DONE (2026-07-10):** the initial `dev-workflow` default bucket (146) was hand-audited and re-homed — 126 rules moved to their true occupation (languages, frontend-web, PCF→enterprise-workflows, databases, security, etc.), leaving 20 genuine cross-cutting workflow rules (git, task-*, spec-driven, templates). Manifest: `_meta/dev-workflow-sweep-manifest.json` (+ undo).
- This is warehouse-grade classification (breadth, reversible), not curated master selection.
