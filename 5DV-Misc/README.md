# 5DV-Misc — the non-agentic catch-all

**This bucket is deliberately NOT agentic.** Everything in the other buckets (Skillz, Agentz, Rulez,
Commandz, Hookz, MCPz, Promptz) shapes an agent's own behavior, capability, or cognition — a thing an
agent *runs* or *is*. Everything here is different in kind: runnable apps, source-code libraries,
tutorials, and packaged tools that support building software *around* an agent, or that are useful
dev-tooling but don't themselves define agent behavior.

If you're shopping for a component to equip an agent with a skill, persona, rule, or tool connection,
this is not the bucket — go to `5DV-Skillz`, `5DV-Agentz`, `5DV-Rulez`, `5DV-Commandz`, `5DV-Hookz`,
or `5DV-MCPz` instead. Come here for starter apps, reference implementations, and standalone tools.

## What's inside

| Folder | What it is |
|---|---|
| `boilerplates/` | Starter app stacks and tutorials — RAG tutorial apps, LLM app tutorials, media-gen apps, landing-page templates, SDK crash courses. Formerly the standalone `5DV-Boilerplatez` bucket, folded in 2026-07-12. |
| `pluginz-skrills/` | A packaged multi-part plugin (skill-management commands + a Rust subagents CLI), kept whole per its own no-decompose convention. Formerly the standalone `5DV-Pluginz` bucket, folded in 2026-07-12. |
| `lib/` | Raw TypeScript library modules (auth, memory, session, workspace helpers) — implementation source code, not a shoppable component. |
| `methods/` | Raw TypeScript backend method modules — same nature as `lib/`. |
| `nemoclaw-presets/` | A standalone preset collection with its own README/LICENSE. |
| `sbugskills/` | A standalone Python tool/package. |
| `self-improving-agent-skills/` | A standalone full-stack app (backend + frontend + example skills). |

## Conventions
- Flat bucket — not on the vocation tree by design. Sub-items can nest as deep as they need to.
- lowercase-kebab-case leaves; `--<source>` suffix on same-name/different-content variants.
- **No** `plugin.json`/`marketplace.json`/`.claude-plugin/` here — the catalog is the only interface.
- Indexed in `../_catalog/catalog.json`. Regenerate with `python _catalog/build_catalog.py`.
- See `../_5DV-AI-OPERATING-GUIDE.md` for the full ruleset.

## Provenance note
2026-07-12: consolidated the former `5DV-Boilerplatez` and `5DV-Pluginz` buckets into this one —
both were "non-agentic" content that had been split into their own top-level buckets without a clear
reason to keep them separate from Misc's own stated purpose. Nothing was deleted; original per-bucket
READMEs are preserved as `_ORIGIN_README.md` inside their new homes.
