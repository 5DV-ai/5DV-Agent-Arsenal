# 5DV-Promptz

Prompts & agent tools — prompt libraries and agent tool implementations.

Flat bucket (Promptz are whole units, not decomposed). Not on the vocation tree by design.

## Conventions
- lowercase-kebab-case leaves; `--<source>` suffix on same-name/different-content variants.
- **No** `plugin.json`/`marketplace.json`/`.claude-plugin/` here — the catalog is the only interface.
- Indexed in `../_catalog/catalog.json`. Regenerate with `python _catalog/build_catalog.py`.
- See `../_5DV-AI-OPERATING-GUIDE.md` for the full ruleset.
