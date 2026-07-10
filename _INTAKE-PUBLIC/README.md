# _INTAKE-PUBLIC — sort queue (the public drop box)

Raw material that is **cleared to be public** but **not yet sorted** into the taxonomy. This is the
holding pen a shopping agent should ignore — nothing here is catalogued until it's sorted out of here.

This folder **is** tracked in git (it's public-safe by definition), but treat everything in it as WIP.

**This is the ONLY folder outside contributors can write to** — the repo runs like an old-fashioned FTP
drop box. The `intake-guard` GitHub Action auto-rejects any pull request that touches anything outside
this folder, deletes files, or overwrites existing ones. See [`../CONTRIBUTING.md`](../CONTRIBUTING.md).
Pair it with branch protection on `main` (require PR + require the `intake-guard` check to pass) so the
rest of the Arsenal is genuinely read-only to everyone but the maintainer.

## Workflow (for the next AI or human) — the standard intake pass
1. **Land** the collection/component here (already vetted as public-safe; if unsure, it belongs in
   `../_INTAKE-PRIVATE/` first).
2. **Strip** foreign packaging before anything else: `.git/`, `.claude-plugin/`, `plugin.json`,
   `marketplace.json`, `install-agents.sh`, bundled `repo/` clones, vector stores, datasets, venvs.
   (See the operating guide — this Arsenal is a *collection of collections*; their packaging is NOT ours.)
3. **Dedup** by normalized content hash: within the batch, then against the existing tree.
4. **Explode** any collection that is really many components crammed as one (one job = one leaf).
5. **Classify** each surviving component into `<bucket>/<vocation>/<occupation>/<job>` per the standard.
6. **Regenerate** the catalog: `python _catalog/build_catalog.py`.
7. **Leave this folder empty** when the pass is done. Quarantine (never silently delete) anything you
   remove; log what was dropped.

See `../_5DV-AI-OPERATING-GUIDE.md` for the authoritative ruleset and `../_5DV-ORGANIZATION-STANDARD.md`
for the taxonomy.
