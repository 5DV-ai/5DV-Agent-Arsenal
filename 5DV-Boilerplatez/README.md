# 5DV-Boilerplatez

Boilerplates — runnable starter stacks / templates (whole projects, flat by nature).

Flat bucket (Boilerplatez are whole units, not decomposed). Not on the vocation tree by design.

## Conventions
- lowercase-kebab-case leaves; `--<source>` suffix on same-name/different-content variants.
- **No** `plugin.json`/`marketplace.json`/`.claude-plugin/` here — the catalog is the only interface.
- Indexed in `../_catalog/catalog.json`. Regenerate with `python _catalog/build_catalog.py`.
- See `../_5DV-AI-OPERATING-GUIDE.md` for the full ruleset.
