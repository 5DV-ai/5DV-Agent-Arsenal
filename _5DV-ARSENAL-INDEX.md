# 5DV Agent Arsenal — Curated Index

> **What this is:** the fleet's **parts warehouse**. When a SAgent is born by *occupation*, its
> `skills/bespoke/` socket is filled FROM here. This index maps occupations → components so a birth
> is a *pull*, not a hunt. Raw material is third-party until 5DV-vetted — see the vetting gate below.
>
> **▶ AI working here: read [`_5DV-AI-OPERATING-GUIDE.md`](_5DV-AI-OPERATING-GUIDE.md) FIRST — it is the law.**
> The interface is [`_catalog/`](_catalog/README.md) (catalog + installer), not scattered manifests.
> Intake: [`_INTAKE-PRIVATE/`](_INTAKE-PRIVATE/) (local-only) → [`_INTAKE-PUBLIC/`](_INTAKE-PUBLIC/) → sort.
> **v4 (2026-07-10, Karnia):** all 7 component buckets on the standard; tonone exploded (189 skills);
> raw buckets sorted; foreign packaging stripped; **7,771 components** total (verified against
> `_catalog/catalog.json`). Repo is going public.
>
> **Provenance:** mined from `Just_AGENTS\` (Karnia's local collection), pushed 2026-06-30.
> **v2 (2026-07-02, Karnia):** `5DV-Skillz` and `5DV-Agentz` reorganized under
> [`_5DV-ORGANIZATION-STANDARD.md`](_5DV-ORGANIZATION-STANDARD.md) — **Vocation → Occupation → Job**,
> exactly 3 levels deep. The old 20-numbered-domain Skillz layout and the standalone VoltAgent-154
> pool no longer exist as structures; every component now lives at
> `<bucket>/<vocation>/<occupation>/<job>`. **The tree itself is now the primary index** — this file
> holds the doctrine (vetting gate, equip map) on top of it.

## The buckets

> **v3 (2026-07-10, Karnia):** intake fully processed, `5DV-Rulez` reorganized onto the standard, and a
> **machine-readable catalog + Claude Code marketplace** now sit on top of the tree — see
> [`_catalog/README.md`](_catalog/README.md). Counts below are catalog component counts (leaf jobs).

| Bucket | Components | Organized? | What it supplies at birth |
|---|---|---|---|
| `5DV-Skillz/` | 6,073 skills | ✅ standard | runnable skills |
| `5DV-Agentz/` | 607 agents + 95 teams | ✅ standard | agent definitions — the bespoke *specialists* an occupation equips |
| `5DV-Rulez/` | 472 rules + 17 collections | ✅ standard | rule / doctrine files |
| `5DV-Commandz/` | 361 | ✅ standard | slash commands |
| `5DV-Hookz/` | 59 | ✅ standard | lifecycle hooks |
| `5DV-MCPz/` | 16 | ✅ standard | MCP servers & configs (ToolPort wiring) |
| `5DV-Promptz/` | 6 | ✅ standard | prompt libraries |
| `5DV-Toolz/` | 0 🌱 | seed | raw tool/function-call contracts — no server, unlike MCPz |
| `5DV-Workflowz/` | 0 🌱 | seed | saved multi-step pipeline/orchestration definitions |
| `5DV-Guardrailz/` | 9 | seeded, flat by subcategory | safety filters (secret-scanning, PII redaction, content-safety, injection defense) |
| `5DV-Evalz/` | 3 | seeded, flat by subcategory | eval/test-harness artifacts (behavior rubrics, regression suites, benchmark adapters) |
| `5DV-Memoryz/` | 0 🌱 | seed, flat by subcategory | memory/entity-schema templates (episodic, semantic, procedural, entity-graph) |
| `5DV-Identityz/` | 0 🌱 | seed, flat by subcategory | full multi-file identity/soul kits (Sovereign/servitor/servo) |
| `5DV-Circuitz/` | 2 | seeded, flat by subcategory | circuit-breaker/cost-governance guards (iteration limits, budget caps, approval gates) |
| `5DV-Misc/` | 51 | flat, non-agentic *(by design)* | starter apps/tutorials (formerly Boilerplatez), packaged plugins (formerly Pluginz), and standalone tools/libraries — **not** shoppable agent components |

🌱 seed buckets (added 2026-07-12) are currently empty — each has its own README defining its
subcategory taxonomy, file-format conventions, and vetting notes for scouting AIs to follow when
populating them. `5DV-Toolz`/`5DV-Workflowz` follow the standard vocation/occupation/job tree;
`5DV-Guardrailz`/`5DV-Evalz`/`5DV-Memoryz`/`5DV-Identityz`/`5DV-Circuitz` use a flat capability-type
taxonomy instead (their subcategories are threat/measurement/architecture types, not professions —
forcing them onto the 8-vocation tree would scatter one concept across all of them for no benefit).

**To shop programmatically:** fetch `_catalog/catalog.json` (7,771 components) and filter by
`type`/`vocation`/`occupation`. **To install:** `python _catalog/install.py add <id> --app claude-code --dest .`
(or `bundle <bucket>:<vocation>/<occupation>`). See [`_catalog/README.md`](_catalog/README.md). The Arsenal
is deliberately free of scattered plugin/marketplace manifests — the catalog is the single interface.

## How to shop (the taxonomy)

8 vocations, shared across all organized buckets — full occupation table in the
[standard](_5DV-ORGANIZATION-STANDARD.md):

`ai-engineering` · `software-engineering` · `cloud-infrastructure` · `security-compliance` ·
`data-analytics` · `business-operations` · `creative-media` · `productivity-knowledge`

- A **skill** for a job: `5DV-Skillz/<vocation>/<occupation>/<skill>/SKILL.md`
- A **specialist agent** for a job: `5DV-Agentz/<vocation>/<occupation>/<agent>.md` (or `.agent.md`, or a team folder)
- **Variants:** same-name components with different content sit side by side with a `--<source>`
  suffix (e.g. `code-reviewer.md` + `code-reviewer--voltagent.md`). Until the vetting pass picks a
  master, compare and take the stronger.
- The former **VoltAgent-154** specialists all survive — dissolved into their occupations (clean name
  or `--voltagent` variant). Its collection scaffolding + subagent-catalog tool: `5DV-Agentz/_meta/legacy-collections/voltagent/`.

## The vetting gate (before ANY component enters a birthed agent)

Raw third-party components do NOT go into `skills/bespoke/` as-is. Each must pass:
1. **Trigger-only description** — the SKILL.md/agent doc describes WHEN to use, not a workflow summary.
2. **Tool-contract gate** — input+output schema, stable error surfaces, read-only hints where applicable.
3. **Security scan** — no eval/exfil/injection hooks; secrets externalized.
4. **Occupation fit** — it maps to a real job in the taxonomy, not "might be useful someday."

*(This gate is the seed of the world-class upgrade rubric — Al's lifecycle: collect → catalog →
upgrade → curate one master per job → monitor. Vetting verdicts should be recorded in the coming
catalog, not in filenames.)*

## Occupation → equip map (starter)

| Occupation (example) | Soul-Type | Pull from (`5DV-Agentz/…`) |
|---|---|---|
| **Backend servitor** | servitor | `software-engineering/backend-api/` (`backend-developer`, `microservices-architect`†) + `software-engineering/languages/` as needed + `data-analytics/databases/` (`database-optimizer`, `postgres-pro`) |
| **Security servitor** | servitor | `security-compliance/security-operations/` (`security-auditor`, `penetration-tester`) + `security-compliance/compliance-privacy/` (`compliance-auditor`) + `security-compliance/application-security/` (`security-engineer`) |
| **Frontend servo** | servo | `software-engineering/frontend-web/` (`frontend-developer`, `react-specialist`) + `creative-media/design-ux/` (`ui-designer`) + `software-engineering/languages/` (`typescript-pro`) |
| **Research servitor** | servitor | `productivity-knowledge/knowledge-research/` (`research-analyst`, `scientific-literature-researcher`) + `business-operations/gtm-sales/` (`competitive-analyst`) |
| **Orchestrator Sovereign** | Sovereign | `ai-engineering/agent-development/` (`agent-organizer`, `multi-agent-coordinator`) + `ai-engineering/context-memory/` (`context-manager`) — *judgment, not hoarding* |
| **GTM / product servitor** | servitor | `productivity-knowledge/project-management/` (`product-manager`) + `business-operations/marketing-content/` (`content-marketer`) + `business-operations/gtm-sales/` (`growth-loops`) |

† `microservices-architect` lives in `software-engineering/architecture-design/`.

> Sovereigns hold **judgment + routing**, not a tool-hoard. servitors/servos carry the narrow
> specialist set. Depth ceiling: commander → worker (2 levels).

## Status
- ✅ Indexed + mapped (this file, v1 2026-06-30 KortX).
- ✅ Skillz + Agentz reorganized to the standard; per-bucket READMEs + `_meta/` manifests + undo scripts (v2 2026-07-02 Karnia).
- ✅ Standard applied to Rulez, Commandz, Hookz, MCPz, Promptz (2026-07-10). `5DV-Misc` stays flat by
  design (whole units, not decomposed) — not pending reorg.
- ✅ Consolidated the former standalone `5DV-Boilerplatez` and `5DV-Pluginz` buckets into `5DV-Misc`
  (2026-07-12) — both were non-agentic content (starter apps, packaged tooling) that didn't need
  their own top-level buckets separate from Misc's own stated purpose. `build_catalog.py` updated
  to actually index `5DV-Misc` (it previously walked right past it — a real gap, now closed).
- ✅ Component catalog built (`_catalog/catalog.json` + `bundles.json` + `install.py` + `build_catalog.py`,
  regenerate via `python _catalog/build_catalog.py`).
- ✅ Fixed a real bug in `walk_raw()` (2026-07-12): it hardcoded `vocation=None`/`occupation=None` for
  every Commandz/Hookz/MCPz/Promptz item even though those buckets have real vocation/occupation
  folders on disk — a declared-but-unwired gap between the docs' claim and the actual catalog data.
  Fixed; bundle groupings jumped from 155 to 210 as a direct result (those items can now actually be
  installed via `bundle <bucket>:<vocation>/<occupation>`, which silently didn't work before).
- ✅ Added 7 seed buckets (2026-07-12) for real component-type gaps identified while auditing coverage:
  `5DV-Toolz`, `5DV-Workflowz`, `5DV-Guardrailz`, `5DV-Evalz`, `5DV-Memoryz`, `5DV-Identityz`,
  `5DV-Circuitz`. Each has a README defining its taxonomy and population guidance.
- ✅ "Moving day" pass (2026-07-12, same day): searched all populated buckets for content that fit a
  new bucket better than its old one. Found and relocated 14 genuinely misfiled items: 9 into
  `5DV-Guardrailz` (3 secret-scanner variants across Hookz/Skillz, prompt-defense, prompt-guard,
  rate-limiter-config, anonymize + audit-pii commands), 3 into `5DV-Evalz` (agent-evaluator,
  agent-eval, eval-harness), 2 into `5DV-Circuitz` (ai-loop, runaway-guard). Deliberately did NOT
  move: domain-specific eval suites (healthcare-eval-harness, red-team-* under security-operations —
  their occupation context outweighs the flat capability-type taxonomy), the general SWE
  "circuit-breaker" design pattern (api-integration/circuit-breaker-setup — a different concept from
  agent-loop governance despite the name), and methodology/how-to skills that teach a capability
  rather than being the artifact itself (agentic-eval, eval-driven-dev). `5DV-Toolz`, `5DV-Workflowz`,
  `5DV-Memoryz`, `5DV-Identityz` got zero moves — confirmed genuinely empty gaps, not misfiled content.
- ☐ Vet components against the gate (batch, by occupation — highest-traffic first).
- ☐ Curate one **master per job** (curation manifest over the warehouse — demote, never delete).
- ☐ Wire vetted masters into the SAgent_Seed `skills/bespoke/` pull-list.
- ☐ Stand up the **monitor loop** (watch source collections; new arrivals → classify / merge / supersede via catalog diff).
