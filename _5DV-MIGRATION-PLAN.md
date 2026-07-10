# 5DV Library Reorg — Migration Plan (Phase 1)
*Drafted by Karnia 2026-06-28. Nothing moves until Al approves. All moves are reversible (same-drive moves + undo log); nothing is deleted.*

## Rule of the seam
- **`Just_AGENTS` = runnable components** (things an agent uses: agents, skills, hooks, rules, commands, MCP, boilerplates, prompts).
- **`Just_NOTES` = reference & reading** (awesome-lists, research, playbooks, notes, assets).
- Every top-level folder becomes `5DV-______` (keep the `z` plurals; keep numbered sub-categories like `01-…20-`).

## Target structure
**`C:\Projects\Just_AGENTS\`**
```
5DV-Agentz/        agent definitions                 [exists]
5DV-Skillz/        skills (keep 01-20 categories)     [exists]
5DV-Hookz/         hooks                              [exists]
5DV-Rulez/         rules                              [exists]
5DV-Commandz/      slash commands                     [new, fill from Intake]
5DV-MCPz/          MCP servers & configs              [new, fill from Intake]
5DV-Misc/          Catch all folder                   [new]
5DV-Pluginz/       plugins                            [new]
5DV-Boilerplatez/  runnable starter stacks/templates  [new]
5DV-Promptz/       prompt libraries                   [new, fill from Intake]
5DV-Intake/        raw collections still to be mined  [new]
```
**`C:\Projects\Just_NOTES\`**
```
5DV-Awesome-Listz/ curated awesome-* lists            [new]
5DV-Research/      deep-dives + papers/ articles/ talks/  [new]
5DV-Playbookz/     how-to playbooks & runbooks         [new]
5DV-Notez/         personal notes + ai-notes vault     [new]
5DV-Assetz/        images & diagrams                   [new]
```

## Phase 1 — top-level moves (whole folders/files; internals untouched)
**Stay in AWESOME:** `5DV-Agentz`, `5DV-Skillz`, `5DV-Hookz`, `5DV-Rulez`.

**AWESOME re-homing:**
- `5DV rag_tutorials/` → `5DV-Boilerplatez/rag_tutorials/` (runnable RAG apps)
- `decontruct folder 01–13` → `5DV-Intake/` (kept as separate subfolders to mine in Phase 2)

**Move OUT of AWESOME → NOTES:**
- ~45 root `Awesome-*.md` / `awesome-*.md` curated lists → `Just_NOTES/5DV-Awesome-Listz/`
- `5DV awesome-web-scraping/` → `Just_NOTES/5DV-Awesome-Listz/`
- Topic deep-dives `5DV Awesome-Multihead-Attention`, `-Physics-Informed-Neural-Netz`, `-Post-Training-Quantization`, `-Preference-Optimization-Algorithms`, `arxiv-deep-research-map.md` → `Just_NOTES/5DV-Research/`
- `5DV - Hermes_setup/`, all `hermes-*.md`, and `*-playbook.md` (claude-skill-engineering, codex-optimization, context-engineering, neural-linking-memory, obsidian-vault-architecture, solana-agent-architecture) → `Just_NOTES/5DV-Playbookz/`
- Misc reference (`Design Patterns.md`, `Learn_CC.md`, `repo-audit-*.md`, `Dark-Web-Full-Guide.md`, `awesome-pastebins.md`, `awesome-reticulum.md`) → `Just_NOTES/5DV-Notez/`

**Inside `Just_NOTES` (tidy in place):**
- `ai-notes/` → `5DV-Notez/ai-notes/`; avatar `.md/.txt`, `Anatomy-of-Agentic-Memory.md` → `5DV-Notez/`
- `articles/`, `papers/`, `talks/` → `5DV-Research/`
- `application.png`, `memory_main-compressed.png`, `road_map.png` → `5DV-Assetz/`
- ⚠️ `KARNIA_IDENTITY_KIT.zip` (35MB) — this is **my** identity kit; it likely belongs in the Karnia repo, not your notes. **Needs your call** (move to Karnia / keep in Assetz / leave).

## Dedupe — QUARANTINE only (to `_review-duplicates/`, never deleted)
Suspected variants/duplicates I'll set aside for your eyes (I will NOT merge or delete):
- `awesome-ai-tools.md` vs `Awesome-AITools.md` vs `awesome-ai-tools-IMAGE.md` vs `awesome-ai-tools-marketing.md`
- `awesome-evals.md` vs `awesome-evals.html` (2MB rendered) vs `awesome-evals-PATTERNS.md`
- `awesome-public-datasets.rst` vs `awesome-public-datasets.zip`
- `awesome-generative-ai.md` vs `-ARCHIVE` vs `-DISCOVERIES`
- `awesome-nvidia-physical-simulation.md` vs `_2.md`
- agent-list files inside `5DV-Agentz` (`Awesome Agent Cortex.md`, `AwesomeAI_Agents.md`, `Awesome_AIAgents.md`)

## Safety model
- All operations are **moves within C:\Projects** (same drive → instant, fully reversible).
- **Nothing deleted.** Uncertain/duplicate/stale → `_review-duplicates/` for your decision.
- An **undo log** (every `from → to`) is written so any/all moves can be reversed.
- Code/repo folders moved as **whole units** — internals never reshuffled.
- Phase 1 = top-level placement only.

## Later phases (after Phase 1 lands)
- **Phase 2:** mine `5DV-Intake/` (the old decontruct folders) → extract real agents/skills/hooks/commands/MCP into their buckets.
- **Phase 3:** tidy the big buckets internally (`5DV-Agentz` is a flat pile of 522; `5DV-Skillz` has 700+ loose items beside its 01-20 categories).
