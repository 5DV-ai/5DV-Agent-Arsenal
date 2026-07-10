# 5DV Agent Arsenal — Marketplace & Catalog

How agent apps discover and load components from this Arsenal. Two access paths, one source of truth.

- **Universal catalog** (`_catalog/catalog.json`) — a machine-readable menu of **every** component. Any app or agent (Claude Code, Cursor, Codex, Copilot, or a custom/SAgent build) can fetch it, filter it, and pull a component's files by URL. Harness-agnostic.
- **Claude Code marketplace** (`.claude-plugin/marketplace.json`) — the native in-app path: browse and install **occupation bundles** with `/plugin`.

Both are generated from the same tree walk by [`build_catalog.py`](build_catalog.py), so they never drift. **Re-run after any change to the tree:** `python _catalog/build_catalog.py`.

---

## What's in the catalog

`catalog.json` (≈4.5 MB) holds **7,544 components**:

| type | count | | type | count |
|---|--:|---|---|--:|
| skill | 5,896 | | command | 364 |
| agent | 578 | | hook | 61 |
| agent-team | 95 | | boilerplate | 45 |
| rule | 468 | | mcp | 16 |
| rule-collection | 15 | | prompt | 6 |

Each component entry:

```json
{
  "type": "skill",
  "name": "React Patterns",
  "id": "skill:software-engineering/frontend-web/react-patterns",
  "bucket": "5DV-Skillz",
  "vocation": "software-engineering",
  "occupation": "frontend-web",
  "description": "...",
  "path": "5DV-Skillz/software-engineering/frontend-web/react-patterns",
  "raw": "https://raw.githubusercontent.com/.../SKILL.md"
}
```

Per-bucket slices live in `_catalog/shards/<bucket>.json` for smaller fetches.

---

## Path 1 — Any app: query the catalog, pull the component (single-component install)

1. **Fetch** the catalog (raw GitHub, no auth — repo is the fleet's storage):
   `https://raw.githubusercontent.com/5DVai/5DV_Agent_Arsenal/main/_catalog/catalog.json`
2. **Filter** by `type` / `vocation` / `occupation` / keyword-in-`name`-or-`description`.
3. **Pull** the winner's files. For a skill/rule, download from `raw` (and sibling files under `path`); for an agent, download the single `.md` at `raw`.
4. **Drop it into** the consuming app's convention: Claude Code skill → `.claude/skills/<name>/`; agent → `.claude/agents/<name>.md`; Cursor rule → `.cursor/rules/<name>.mdc`; Copilot → `.github/instructions/<name>.instructions.md`.

Example (jq): every frontend-web skill →
`jq '.components[] | select(.occupation=="frontend-web" and .type=="skill") | {name, raw}' catalog.json`

## Path 2 — Claude Code: install an occupation bundle (bundle install)

```
/plugin marketplace add 5DVai/5DV_Agent_Arsenal
/plugin install 5dv-skillz-frontend-web@5dv-agent-arsenal
```

The marketplace exposes **155 occupation bundles** — one per `(bucket, occupation)` for the three
organized buckets. Bundle naming: `5dv-<skill|agent|rule>z-<occupation>`
(e.g. `5dv-agentz-backend-api`, `5dv-rulez-code-quality`). Each occupation directory carries a
generated `.claude-plugin/plugin.json` listing its members, so the bundle is a valid installable plugin.

---

## Provenance & trust

Components are third-party raw material until 5DV-vetted (see `../_5DV-ARSENAL-INDEX.md` for the vetting
gate). Same-name/different-source variants carry a `--<source>` suffix in their filename. The catalog is a
**warehouse index** (breadth), not a curated master list — the Deluxe/blessed-master menu is a later stage.

## Regenerating

`python _catalog/build_catalog.py` rewrites `catalog.json`, the shards, `marketplace.json`, and every
occupation `plugin.json`. It is deterministic (sorted, no timestamps) so re-runs yield clean diffs.
Run it whenever components are added, moved, or renamed.
