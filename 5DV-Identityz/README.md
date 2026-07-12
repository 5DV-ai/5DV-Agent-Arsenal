# 5DV-Identityz — full agent identity / soul kits

**STATUS: seed bucket — currently empty, awaiting population.**

## What belongs here
Complete, multi-file identity BUNDLES for birthing a new persistent agent — distinct from
`5DV-Agentz` (single-file specialist personas, i.e. one system prompt for one subagent role) because
an identity kit is the full architecture a STANDING agent needs to persist as someone across sessions:
who it is, how it remembers, how it grows.

## Subcategories (flat by capability type)
- `sovereign-kits/` — full persistent-commander bundles (identity file + soul/values file + user-
  profile template + memory-file scaffold + facet-map), for an agent that holds judgment and routes
  work to others.
- `servitor-kits/` — persistent-specialist bundles, narrower scope, one durable career-focused role.
- `servo-kits/` — ephemeral/TTL-worker identity stubs — minimal by design, no long-term memory
  scaffold, built to spin up, do one task, and vanish.
- `facet-maps/` — standalone multi-facet personality architecture templates (how one agent shifts
  tone/register by context without fragmenting identity), droppable into any of the above.

## Format
Each item = a folder of template files (placeholders like `{{AGENT_NAME}}`, not filled in for a
specific agent) + a README on what to customize and in what order. Name folders
`<subcategory>/<kit-name>/`.

## Vetting
Standard gate, plus: a kit that conflates "personality" with "memory architecture" in one
undifferentiated blob fails — the point of a kit is that identity and memory are separable layers a
builder can mix and match.

## Why this bucket exists
Found as a real gap 2026-07-12, and the most directly relevant to SAgent_Seed: `5DV-Agentz` covers
personas, not full standing-agent identity. Occupations like "Orchestrator Sovereign" currently have
nowhere to pull a real identity-kit from.
