# Contributing to the 5DV Agent Arsenal

This repo runs like an **old-fashioned FTP drop box**. There is exactly one thing you can do as an
outside contributor: **drop candidate components into `_INTAKE-PUBLIC/`.** Everything else is read-only.

## The rules (enforced automatically)

A GitHub Action (`.github/workflows/intake-guard.yml`) checks every pull request. Your PR is
**automatically rejected** unless *all* of these hold:

- ✅ Every file you add lives under **`_INTAKE-PUBLIC/`**.
- ❌ You do **not** modify, rename, or delete anything outside `_INTAKE-PUBLIC/`.
- ❌ You do **not** delete or overwrite files (drop box = add-only; you can't remove others' uploads).

If the check fails, the PR cannot be merged. There is no way to hand-edit the catalog, the taxonomy,
or any existing component through a contribution — that's by design.

## How to contribute a component

1. **Fork** this repo (top-right on GitHub).
2. Add your candidate under `_INTAKE-PUBLIC/` — a skill folder, an agent `.md`, a rule, a command,
   a hook, an MCP config, a prompt, or a small collection. Put it in a clearly-named subfolder, e.g.
   `_INTAKE-PUBLIC/your-thing/`.
3. Include a short note (a `README.md` next to it) saying what it is and where it came from.
4. **Do not** include secrets, API keys, credentials, PII, bundled `node_modules`/venvs/datasets, or a
   `.git/` folder. Those get rejected in review even if the guard passes.
5. Open a **Pull Request**. The intake-guard check runs automatically.

## What happens next

Accepted drops are **not** live yet. After the maintainer merges an intake PR, 5DV's own tooling vets
the material, strips any leftover packaging, deduplicates it, classifies it into the
`bucket/vocation/occupation/job` taxonomy, and regenerates the catalog. Only *then* does it become part
of the Arsenal — and `_INTAKE-PUBLIC/` is emptied again. If a drop isn't deemed worthy, it's declined.

The full ruleset the maintainer/tooling follows lives in
[`_5DV-AI-OPERATING-GUIDE.md`](_5DV-AI-OPERATING-GUIDE.md).

## Note on "public"

This repo is public: anyone may read, clone, or fork it. "Read-only" protects *this* copy — it doesn't
stop anyone copying the contents into their own fork. Never drop anything here you wouldn't want public.
Truly private material belongs in the maintainer's local `_INTAKE-PRIVATE/` (which is gitignored and
never published), not here.
