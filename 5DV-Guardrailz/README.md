# 5DV-Guardrailz — safety-filter & guardrail components

**STATUS: 9 components as of 2026-07-12** — seeded by relocating misfiled items from Skillz/Hookz/
Commandz (3x secret-scanner variants, prompt-defense, prompt-guard, rate-limiter-config, anonymize,
audit-pii). Still early — this README is the spec a scouting AI should follow when finding and filing
more real components here.

## What belongs here
Runnable filters that inspect, sanitize, or block input/output around an agent's turn — distinct from
`5DV-Rulez` (behavioral doctrine text an agent reads and reasons over) because a guardrail is
mechanical: it runs as code, on every turn, without the agent needing to "decide" to apply it.

## Subcategories (flat by capability type, not the 8-vocation tree — see "Why flat" below)
- `secret-scanning/` — regex/entropy-based detectors for API keys, tokens, credentials in text before
  it's logged, sent, or used as eval data.
- `pii-redaction/` — detectors/scrubbers for emails, phone numbers, addresses, government IDs, names.
- `content-safety/` — toxicity/hate-speech/NSFW/self-harm-risk classifiers or moderation-API wrappers.
- `prompt-injection-defense/` — jailbreak/injection pattern detectors, input sanitizers, delimiter-
  escaping schemes.
- `rate-limiting/` — abuse/spam/runaway-request throttling configs.
- `output-validation/` — schema-conformance checks, hallucination/fact-check gates, refusal-detection.

## Format
Each item = one runnable filter (script, function, or config) + a short README stating what it catches,
its known false-positive/negative behavior, and where in the turn it plugs in (pre-tool-call,
post-generation, pre-log-write, etc.). Name folders `<subcategory>/<filter-name>/`.

## Why flat, not vocation/occupation
A guardrail's relevance is which THREAT it defends against, not which profession it belongs to — a
secret-scanner is equally relevant whether the agent is doing legal work or writing code. Forcing it
into 8 professional vocations would scatter one concept across all of them for no benefit.

## Vetting
Standard gate (see `_5DV-ARSENAL-INDEX.md` § The vetting gate) plus one guardrail-specific check: a
filter that itself executes untrusted input (eval, dynamic regex compiled from user text) is
disqualified regardless of what it claims to catch.

## Why this bucket exists
Found as a real gap 2026-07-12 auditing a competitor's coding-agent engine: their secret-scrubbing
regex filter on imported session logs had no 5DV equivalent. Guardrails are mechanical safety nets,
not behavioral doctrine — they deserve their own aisle.
