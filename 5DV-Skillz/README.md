# 5DV-Skillz — skill library taxonomy

**6,075 skills**, organized 3 levels deep: **Vocation → Occupation → Job** (the skill folder *is* the job).
Path pattern: `<vocation>/<occupation>/<skill>/SKILL.md` — e.g. `software-engineering/frontend-web/react-patterns/`.
The initial 1,199-skill collection was reorganized on 2026-07-02 by Karnia, then expanded through later intake. The original move log remains in [`_meta/reorg-manifest.json`](_meta/reorg-manifest.json), reversible via `node _meta/undo-reorg.js` for that historical batch.

## Vocations

| Vocation | Occupations |
|---|---|
| **ai-engineering** | agent-development · claude-code · github-copilot · skill-authoring · prompt-engineering · context-memory · llm-integration · mcp-development · evals-observability · machine-learning · mlops · rag-retrieval |
| **software-engineering** | frontend-web · backend-api · api-development · api-integration · languages · mobile · desktop-tooling · architecture-design · code-quality · testing-qa · performance · dev-workflow · web3-blockchain |
| **cloud-infrastructure** | devops-cicd · platform-engineering · aws · azure · gcp · networking-homelab · observability-sre |
| **security-compliance** | application-security · security-operations · ai-agent-security · compliance-privacy |
| **data-analytics** | databases · data-engineering · analytics-bi · database-migration |
| **business-operations** | gtm-sales · marketing-content · workflow-automation · enterprise-workflows · industry-solutions · finance-trading · salesforce |
| **creative-media** | motion-animation · video-production · graphics-3d · generative-media · design-ux |
| **productivity-knowledge** | documentation · diagrams-visuals · project-management · personal-productivity · knowledge-research |

## Conventions

- **Naming:** folders are lowercase kebab-case (`social-media-posting`, not `Social Media Posting`).
- **One skill = one folder** containing `SKILL.md` (plus optional `references/`, `agents/`, `assets/`, `scripts/`).
- **Classify by primary function, not vendor** — e.g. `power-bi-*` lives in `data-analytics/analytics-bi`, `flowstudio-power-automate-*` in `business-operations/workflow-automation`.
- Framework-specific security skills (`django-security`, etc.) live in `security-compliance/application-security`; framework testing lives with the framework; language testing lives with the language.

## Housekeeping locations

- `_meta/` — reorg manifest + undo script, reference lists (former loose `*.md` awesome-lists, `nfo.md`), and the 20 legacy `NN-category` READMEs.
- `../_review-duplicates/skillz-reorg/` — quarantined duplicates and name collisions (never deleted): `deep-research_2`, `security-review_2`, loose `api-design.md`/`security-review.md`/`tdd-workflow.md`, `from-02/everything-claude-code`, and cross-source collisions suffixed `--from-<source>`.
- `../5DV-Misc/self-improving-agent-skills/` — a full app (backend/frontend), not a skill; parked in Misc.
- The 10 skills extracted from `from-01-plugins` (agency-os, shipwright, tonone, n8n-workflow-designer, …) keep their plugin-style layout with `SKILL.md` nested one level deeper (e.g. `skill-adapter/SKILL.md`).
