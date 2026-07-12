# 5DV-Circuitz — circuit-breaker & cost-governance components

**STATUS: 2 components as of 2026-07-12** — seeded by relocating misfiled items from Skillz
(ai-loop, runaway-guard). Note: `circuit-breaker-setup` (software-engineering/api-integration) was
deliberately LEFT in Skillz — it's the distributed-systems fault-tolerance pattern (API-call retry/
trip logic), a different concept from agent-loop/cost governance despite the name coincidence. Still
early.

## What belongs here
Reusable GUARDS against runaway autonomous behavior — distinct from `5DV-Guardrailz` (which filters
content/safety) because a circuit-breaker guards against a LOOP or a BUDGET going wrong, not against
unsafe content.

## Subcategories (flat by capability type)
- `iteration-limits/` — max-loop-count / max-recursion-depth guard patterns for any self-invoking or
  self-improving process.
- `cost-budgets/` — token-spend or dollar-spend caps with a hard kill-switch when exceeded.
- `runaway-detection/` — repetition/stuck-loop detectors (same output N times, no progress signal).
- `approval-gates/` — human-in-the-loop checkpoint patterns before an irreversible action (delete,
  force-push, spend above a threshold, external message send).

## Format
Each item = a runnable guard (a small skill, a wrapper function, or an enforced config) + a README
stating the trigger threshold and exactly what happens when it fires (halt? escalate? both?).

## Vetting
Standard gate, plus: a breaker with no verified test of its OWN triggering — nobody ever actually made
it trip and confirmed it stopped the loop — doesn't get filed as trusted. Same "execution is the
verifier" standard as everything else in this warehouse.

## Why this bucket exists
Found as a real gap 2026-07-12. Directly relevant: 5DV's own standing doctrine requires hard circuit-
breakers and iteration limits on every autonomous loop, yet there was no shoppable component for the
pattern itself.
