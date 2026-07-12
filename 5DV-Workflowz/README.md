# 5DV-Workflowz — multi-step pipeline / orchestration definitions

**STATUS: seed bucket — currently empty, awaiting population.**

## What belongs here
Serialized, saved DEFINITIONS of a multi-step flow chaining several skills/agents/tools together in
order — distinct from `5DV-Agentz`'s `agent-team` type (which defines WHO coordinates) because a
workflow defines the SEQUENCE/GRAPH itself: what runs after what, on what condition, with what data
handed forward.

## Taxonomy
On the standard 3-level tree like Skillz/Agentz/Rulez: `<vocation>/<occupation>/<workflow-name>/`.

## Format
Each item = a pipeline definition (YAML/JSON step graph, referencing skill/agent IDs where possible
rather than inlining their logic) + a README describing the flow in prose and what triggers it.

## Vetting
Standard gate, plus: a workflow referencing a skill/agent/tool ID that doesn't actually exist in the
Arsenal fails immediately — a pipeline is only as trustworthy as its resolvable parts.

## Why this bucket exists
Found as a real gap 2026-07-12: `agent-team` (95 items) covers coordination structure, but nothing
captures the actual saved sequence/graph of steps — the thing a LangGraph/CrewAI-style flow would be.
