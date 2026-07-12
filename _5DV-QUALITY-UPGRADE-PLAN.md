# 5DV Quality Upgrade Plan and Handoff Ledger

This is the resumable execution plan for raising component quality across the Arsenal. Future AIs must read `_5DV-AI-OPERATING-GUIDE.md`, `_5DV-ORGANIZATION-STANDARD.md`, and `_5DV-COMPONENT-QUALITY-STANDARD.md` before continuing.

## Acceptance contract

- Improve average-quality components in bounded, reviewable passes.
- Preserve taxonomy, provenance, licenses, variants, and behavior unless a pass explicitly changes them.
- Use repository evidence and executable checks; never claim quality from formatting alone.
- Leave a uniform checkpoint so another AI can resume without reconstructing decisions.

## Capability shopping result

| Need | Arsenal source | Decision |
|---|---|---|
| Project capability selection | `project-skill-audit` | Reuse; baseline score 86, so defer refinement until a focused solid-quality pass |
| Skill trigger/static optimization | `skill-optimizer` | Reuse concepts; its report-only/session assumptions are too narrow for the Arsenal |
| Skill authoring patterns | `writing-skills` and first-party Codex `skill-creator` | Use first-party rules as authority; schedule the local variant for cleanup |
| Skill compliance review | `skill-auditor` agent | Use as a comparison source; do not adopt its vendor-specific required fields blindly |
| Supply-chain review | `skill-audit` | Reuse for imported executable skills; verify external statistics before repeating them |
| Cross-tool skill management | `manage-skills` | Upgrade in pass 1; replace stale fixed-path and destructive defaults with discovery-first safe operations |
| Regression evaluation | `5DV-Evalz/regression-suites/eval-harness` | Upgrade in pass 1 |
| Catalog integration | `_catalog/build_catalog.py` | Reuse as the required integration check |
| Arsenal-specific multi-pass uplift | Not found | Created `upgrade-arsenal-components` in pass 1 |

## Inventory gap ledger

| ID | Capability missing | Resolution | Status |
|---|---|---|---|
| GAP-001 | Arsenal-specific component scoring, preservation rules, batch limits, and resumable handoff | Create `upgrade-arsenal-components`, static audit script, rubric, and root standard | Completed in pass 1 |
| GAP-002 | Type-aware deterministic validators for agents, rules, commands, hooks, MCP configs, prompts, tools, and workflows | Build incrementally after the skill validator proves the pattern | Backlog |
| GAP-003 | Provenance ledger connecting modified warehouse files to upstream source revisions | Design a catalog-compatible sidecar under `_catalog/` without scattered manifests | Backlog |
| GAP-004 | Safe automated detection of unsupported harness commands and stale platform paths | Research primary platform specs, then add rule-based checks with low false-positive rates | Backlog |
| GAP-005 | Catalog regeneration included ignored local leftovers | Filter generated components through Git-visible paths and add a regression check | Completed in pass 1 |

## Phased plan

1. **Foundation:** establish the standard, workflow skill, deterministic skill baseline, and pass ledger.
2. **Meta-layer:** upgrade the skills, agents, and evals that select, author, audit, and validate other components.
3. **Skill waves:** process average skills by vocation/occupation and recurring defect class, at most five ordinary skills per pass.
4. **Instruction waves:** add type-aware checks for agents, rules, commands, and prompts; upgrade bounded batches.
5. **Executable waves:** handle hooks, tools, MCP configs, workflows, and runnable assets with focused security and runtime tests.
6. **Deluxe candidates:** nominate high-performing variants for a separate best-of layer without deleting warehouse variants.

## Pass ledger

### Pass 1 — Foundation and meta-layer

- **Status:** Completed
- **Scope:** quality standard, upgrader skill, static skill audit, cross-tool skill management, and eval harness
- **Batch limit:** two existing components plus the new workflow component and root governance files
- **Preserved invariants:** warehouse breadth, source metadata, taxonomy, catalog IDs, and existing public behavior
- **Planned checks:** Python compile, skill validation, static before/after scoring, relative-link checks, catalog regeneration, and final diff review
- **Targets:** `skill:ai-engineering/skill-authoring/manage-skills` (62 baseline) and `eval:regression-suites/eval-harness` (67 baseline)
- **Selection correction:** `project-skill-audit` scored 86 and was removed from the average-quality batch
- **Repository baseline:** 6,291 skill-format components scanned — 812 ready, 2,888 solid, 2,099 average, 332 weak, and 160 unsafe/broken candidates requiring investigation rather than bulk edits
- **After static scores:** `manage-skills` 100; `eval-harness` 100 after validator-compatible metadata repair; `upgrade-arsenal-components` 100
- **Catalog integration:** generator now excludes Git-ignored local leftovers; regression test passed; regenerated catalog contains 7,773 components and 6,075 skills
- **Verification:** all three touched skills passed the first-party validator; audit and catalog Python files compiled; catalog visibility regression passed; catalog rebuilt successfully
- **Residual risk:** static scores prove structure and references, not real-world trigger reliability; future passes should add isolated behavioral trials
- **Next recommended pass:** use the baseline report to select up to five average `ai-engineering/skill-authoring` skills sharing one defect class

### Pass 2 — Safe compliance measurement

- **Status:** Completed
- **Starting commit and branch:** `b690002a6dc9c4b84186c71bc16ac567b68dd317` on `main`, continuing the uncommitted pass 1 worktree
- **Scope and batch limit:** one complex executable skill, `skill:ai-engineering/skill-authoring/skill-comply`
- **Capabilities selected from the Arsenal:** `upgrade-arsenal-components`, `skill-audit`, `eval-harness`, first-party skill validator, component pytest suite, and catalog visibility regression
- **Inventory gaps discovered:** no new component is required; the installed environment lacks the `claude` executable required for live generation and scenario trials
- **Baseline evidence:** static score 71; 33 unit tests passed; Python 3.13.7 and uv 0.11.6 available; `claude` CLI unavailable
- **Preserved invariants:** Claude stream-json execution model, three pressure levels, LLM classification, deterministic temporal grading, report format, catalog ID, and `metadata.origin`
- **Focused evals:** default runs must not execute model-generated setup commands; explicit opt-in must preserve prior setup behavior; missing Claude CLI must fail before network/model work with a clear message; unit tests and dry static validation must pass without Claude
- **Changes made:** made generated setup execution opt-in; limited opted-in setup to sandbox-contained native `mkdir`/`touch`; rejected traversal, empty scenario IDs, unsupported operations, and malformed commands; moved the sandbox under the OS temporary directory; added Claude CLI preflight; hardened generator/classifier prompts against embedded instructions; corrected generation-only cost claims; documented prerequisites, trust boundaries, outputs, verification, and failure behavior
- **Before/after assessment:** static score 71 → 100; manual rubric 62 → 94 (remaining limitation: Claude still receives Bash during scenario execution, so this is not a hardened security sandbox)
- **Verification and observed results:** 8 focused safety/CLI tests passed, then 36/36 component tests passed; Python compilation passed; missing-Claude preflight exited 2 with the documented message; first-party validator passed; static audit scored 100; catalog visibility test and deterministic catalog rebuild passed
- **Live evaluation:** `NOT RUN` because `claude` is not installed on this machine; no runtime compliance or cost claim was made
- **Residual risks:** semantic spec/scenario/classification steps remain model-judged and prompt-sensitive; untrusted targets should run only in a disposable environment with explicit model-use authorization
- **Next recommended pass:** upgrade the remaining average text-only authoring skills `10-andruia-skill-smith` and `writing-skills--openclaw-medical-skills`, preserving their Spanish and OpenClaw-specific identities while fixing routing, output, failure, and portability contracts

## Pass record template

Copy this section for each new pass:

```markdown
### Pass N — Short title

- Status:
- Starting commit and branch:
- Scope and batch limit:
- Capabilities selected from the Arsenal:
- Inventory gaps discovered:
- Targets and catalog IDs:
- Baseline evidence:
- Preserved invariants:
- Changes made:
- Verification and observed results:
- Residual risks:
- Next recommended pass:
```
