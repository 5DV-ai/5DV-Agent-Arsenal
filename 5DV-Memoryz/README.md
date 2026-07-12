# 5DV-Memoryz — memory & entity-schema templates

**STATUS: seed bucket — currently empty, awaiting population.**

## What belongs here
Proven DATA-MODEL patterns for how an agent remembers — distinct from `5DV-Skillz` (behavior) and
`5DV-Rulez` (doctrine) because a memory schema is architecture: the shape of the storage itself,
before any skill or rule ever touches it.

## Subcategories (flat by capability type)
- `episodic-schemas/` — event/interaction log models (what happened, when, with what outcome).
- `semantic-schemas/` — durable fact/knowledge storage models (what's true, how confident, since when).
- `procedural-schemas/` — skill/habit/how-to storage models (what worked, how often, at what cost).
- `entity-graph-schemas/` — knowledge-graph node/relation models (who/what relates to whom/what, how).
- `working-memory-schemas/` — short-term session/context-window state models.

## Format
Each item = a schema definition (JSON Schema, Zod, SQL DDL, or an entity-definition JSON) + a README
explaining the memory theory behind it and when it earns its complexity over a simpler flat log.

## Vetting
Standard gate, plus: a schema with no worked example (at least one populated sample record) is
incomplete — schemas are easy to design on paper and hard to get right in practice.

## Why this bucket exists
Found as a real gap 2026-07-12: this is architecture-level, and nothing in the Arsenal represented it
before now, despite memory design being one of the hardest, highest-leverage parts of building an agent.
