# 5DV-Agentz — agent library taxonomy

**673 agents**, organized per [`_5DV-ORGANIZATION-STANDARD.md`](../_5DV-ORGANIZATION-STANDARD.md): **Vocation → Occupation → Job**, exactly 3 levels deep — the agent file (or team folder) *is* the Job.
Path pattern: `<vocation>/<occupation>/<agent>` — e.g. `software-engineering/frontend-web/react-specialist.md`.
Reorganized 2026-07-02 by Karnia; full move log in [`_meta/reorg-manifest.json`](_meta/reorg-manifest.json), reversible via `node _meta/undo-reorg.js`.

Same 8 vocations and occupation set as 5DV-Skillz (see the standard for the full table), plus the occupation added for this bucket: `productivity-knowledge/lifestyle-consumer` (personal-life assistant apps: travel, fitness, recipes, wellbeing…).

## Formats found here (all kept as-is internally)

- `*.md` — Claude-style subagent definitions.
- `*.agent.md` — GitHub Copilot custom agents (extension preserved as format marker).
- **Folders** — runnable agent apps (Python/Node) and multi-agent teams (e.g. `tonone/`, `ai-travel-planner-agent-team/`); a coherent team counts as one Job.

## Variants (warehouse rule: keep breadth)

**84 agents carry a `--<source>` suffix** (e.g. `code-reviewer--voltagent.md`): same name as another agent in the tree but **different content** — both kept side by side per the warehouse vision. Sources: `--voltagent` (the VoltAgent-154 collection, dissolved into the tree), `--from-02`, `--variant`. Byte-identical dupes (there were none) would go to quarantine instead.

## Housekeeping locations

- `_meta/reference-lists/` — awesome-lists and reference docs found among agents (agent-payment protocols, harnessing playbook, trend signals).
- `_meta/harness-configs/` — the `Claude-2`, `Codex`, `Cursor` folders: harness instruction files (AGENTS.md/CLAUDE.md/.mdc rules), not agents. Candidates for `5DV-Rulez` — Al's call.
- `_meta/legacy-collections/voltagent/` — VoltAgent collection scaffolding: category READMEs, plugin manifests, and `tools/subagent-catalog` (**note:** that catalog tool is relevant to the Phase-3 warehouse-menu vision).
- `../_review-duplicates/agentz-reorg/` — reserved for exact dupes/unresolvable collisions (empty this run).
