# 5DV Organization Standard — Vocation → Occupation → Job
*Ratified by Al 2026-07-02 after the 5DV-Skillz reorg ("what you did was perfection — create that as the standard"). Maintained by Karnia. This governs most component buckets in the Arsenal (`5DV-Skillz`, `5DV-Agentz`, `5DV-Commandz`, `5DV-Hookz`, `5DV-Toolz`, `5DV-Workflowz`, …).*

*Exception, added 2026-07-12: `5DV-Guardrailz`, `5DV-Evalz`, `5DV-Memoryz`, `5DV-Identityz`, `5DV-Circuitz` use a flat capability-type taxonomy instead of this vocation tree — see `_5DV-AI-OPERATING-GUIDE.md` §2b for why, and each bucket's own README for its subcategory list.*

## 1. The shape: exactly 3 levels deep

```
<bucket>/<vocation>/<occupation>/<job>
```

- **Vocation** — the broad career field (8 fixed, see §2).
- **Occupation** — the specialty within it (~50, extensible, see §5).
- **Job** — the component itself. A skill folder, an agent file, a command file — **the leaf IS the job**. No fourth category layer, ever: hundreds of 2–3-item folders kill browsability, which defeats the warehouse/catalog vision.

Example: `5DV-Skillz/software-engineering/frontend-web/react-patterns/`

## 2. The 8 Vocations (fixed — do not add without Al)

| Vocation | Occupations |
|---|---|
| **ai-engineering** | agent-development · claude-code · github-copilot · skill-authoring · prompt-engineering · context-memory · llm-integration · mcp-development · evals-observability · machine-learning · mlops · rag-retrieval |
| **software-engineering** | frontend-web · backend-api · api-development · api-integration · languages · mobile · desktop-tooling · architecture-design · code-quality · testing-qa · performance · dev-workflow · web3-blockchain |
| **cloud-infrastructure** | devops-cicd · platform-engineering · aws · azure · gcp · networking-homelab · observability-sre |
| **security-compliance** | application-security · security-operations · ai-agent-security · compliance-privacy |
| **data-analytics** | databases · data-engineering · analytics-bi · database-migration |
| **business-operations** | gtm-sales · marketing-content · workflow-automation · enterprise-workflows · industry-solutions · finance-trading · salesforce |
| **creative-media** | motion-animation · video-production · graphics-3d · generative-media · design-ux |
| **productivity-knowledge** | documentation · diagrams-visuals · project-management · personal-productivity · knowledge-research · lifestyle-consumer |

## 3. Classification rules

1. **Classify by primary function, not vendor.** Power BI → `data-analytics/analytics-bi`; Power Automate → `business-operations/workflow-automation`.
2. **Framework beats language, function beats framework.** `django-patterns` → backend-api; `django-security` → application-security; `python-testing` → languages.
3. **Professional verticals** (healthcare, legal, insurance, logistics, real estate, HR) → `business-operations/industry-solutions`. **Personal-life assistants** (travel, fitness, recipes, wellbeing) → `productivity-knowledge/lifestyle-consumer`.
4. One home per component. When two homes are defensible, pick the one a "shopping" agent would try first, and be consistent with the nearest precedent in the tree.

## 4. Naming rules

- **lowercase-kebab-case** for every folder and file basename (`social-media-posting`, never `Social Media Posting` or `ai_travel_agent`).
- Format-marker extensions are preserved as-is (`.agent.md` for Copilot agents, `.md` for Claude-style, `.mdc` for Cursor) — the basename is what gets normalized.
- No `_2` / `-copy` / `another-` variant suffixes survive at the leaf: variants either earn a distinct descriptive name or go to quarantine for review.
- Internal contents of a component (its SKILL.md frontmatter, nested layout) are **not** rewritten during reorganization — moves and renames only.

## 5. Extending the taxonomy

- New **occupation**: allowed when a genuine cluster (≥5 components) has no defensible home. Add it to the table in §2 in the same commit.
- New **vocation**: Al's call only.
- Never delete an occupation that still has components.

## 6. Housekeeping conventions

- `<bucket>/_meta/` — reorg manifest (`reorg-manifest.json`), undo script (`undo-reorg.js`), reference lists / awesome-lists found among components, legacy category READMEs.
- `_review-duplicates/<bucket>-reorg/` (Arsenal root) — duplicates, near-variants, and name collisions. **Quarantine, never delete.** Collisions get a `--from-<source>` provenance suffix.
- Whole runnable apps that aren't components, including starter-stack boilerplates → `5DV-Misc/`.
- Every bucket root gets a `README.md`: count, taxonomy table, conventions, housekeeping locations.

## 7. The process (repeat per bucket)

1. **Checkpoint** — git commit the untouched state before anything moves.
2. **Inventory** — count entries, identify formats, open every oddball container/collection.
3. **Classify** — script with explicit map + family rules; parent-category inheritance for pre-categorized collections; dry-run must report **0 unmatched** before executing.
4. **Execute** — same-drive renames; manifest + undo script written to `_meta/`.
5. **Verify** — leaf count matches expectation, tree is exactly 3 deep, spot-check moved/renamed items.
6. **Commit** locally (never push unattended) and write the bucket README.

Applied so far: **5DV-Skillz** (2026-07-02, 1,199 skills, commit `1347eef`) · **5DV-Agentz** (2026-07-02, 673 agents incl. 84 `--<source>` content-variants kept per warehouse rule).

### Amendment (from the Agentz run)
- **Same-name, different-content variants stay in-tree** with a `--<source>` provenance suffix (e.g. `code-reviewer--voltagent.md`). Only byte-identical copies go to quarantine. This supersedes a strict reading of §4's "no variant suffixes" — provenance suffixes ARE the distinct descriptive name.
- **A coherent multi-agent team folder counts as one Job** (don't scatter a team's members across occupations).
