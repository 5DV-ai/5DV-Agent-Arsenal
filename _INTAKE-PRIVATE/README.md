# _INTAKE-PRIVATE — drop zone (LOCAL ONLY, never published)

Raw, unsorted material that is **not yet cleared for the public Arsenal** — anything you're unsure
about, anything that might carry secrets/keys/PII, or private/proprietary sources.

**This folder's contents are gitignored** (see `.gitignore`) — they stay on your machine and are
**never pushed to GitHub**, even after the Arsenal goes public. Only this README and the `.gitignore`
are tracked, so the folder exists in the repo as a labelled drop zone.

## Workflow (for the next AI or human)
1. Drop a collection/skill/agent/rule/etc. here.
2. Vet it: scan for secrets, licenses, and whether it's safe/appropriate to publish.
3. **Safe to publish** → move to `../_INTAKE-PUBLIC/` and follow that sort flow.
4. **Keep private** → leave it here (it never leaves the machine) or move it out of the repo entirely.
5. Never commit raw private material. If you catch any tracked, `git rm --cached` it immediately.

See `../_5DV-AI-OPERATING-GUIDE.md` for the full intake → classify → catalog ruleset.
