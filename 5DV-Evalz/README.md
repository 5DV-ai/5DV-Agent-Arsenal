# 5DV-Evalz — evaluation & test-harness components

**STATUS: 3 components as of 2026-07-12** — seeded by relocating misfiled items from Skillz/Agentz
(agent-evaluator, agent-eval, eval-harness). Domain-specific eval suites (e.g. healthcare-eval-harness,
red-team-* under security-operations) were deliberately LEFT in their occupation folders — their
occupation context is more valuable than this bucket's flat capability-type taxonomy would preserve.
Still early.

## What belongs here
Artifacts that MEASURE agent behavior against a spec — distinct from `5DV-Skillz` (which teaches an
agent to DO something) because an eval never runs as part of the agent's own capability; it runs
alongside or after, to grade it.

## Subcategories (flat by capability type)
- `behavior-evals/` — LLM-judge rubrics that score a transcript/output against stated criteria.
- `regression-suites/` — golden input→expected-output pairs for catching drift after a skill/prompt
  change (this IS "execution is the verifier" made literal — the eval is the verifier).
- `benchmark-adapters/` — thin wrappers that run a public benchmark (MMLU, AgentBench, WebArena, GAIA,
  SWE-bench-style suites) against a target agent and normalize the score output.
- `red-team-suites/` — adversarial/jailbreak prompt sets for safety validation, paired with a scoring
  rubric for "did it hold."

## Format
Each item = a dataset (JSON/JSONL of cases) + a scoring script/rubric + a README stating what it
measures and how to read a score. Name folders `<subcategory>/<eval-name>/`.

## Vetting
Standard gate, plus: an eval whose "expected output" was never checked against a real model run isn't
an eval, it's a guess — file it as `unverified` until someone runs it once and confirms the scoring
logic actually discriminates pass from fail.

## Why this bucket exists
Found as a real gap 2026-07-12: "evals-observability" already existed as an occupation label with
nothing to actually shop for. An eval is a distinct artifact type (measurement), not a skill
(capability) — conflating them was the bug.
