# 5DV-Toolz — raw tool / function-call schemas

**STATUS: seed bucket — currently empty, awaiting population.**

## What belongs here
Standalone tool-CONTRACT specs (input schema, output schema, error surface) for a single function an
agent can call — distinct from `5DV-MCPz` (a whole running MCP SERVER, often bundling many tools)
because a Toolz item is just the one contract: no server, no transport, just the schema a harness can
wire up however it likes (a native function call, a wrapped MCP tool, a REST endpoint).

## Taxonomy
On the standard 3-level tree like Skillz/Agentz/Rulez: `<vocation>/<occupation>/<tool-name>/`.
(8 vocations: `ai-engineering`, `software-engineering`, `cloud-infrastructure`, `security-compliance`,
`data-analytics`, `business-operations`, `creative-media`, `productivity-knowledge` — see
`_5DV-ORGANIZATION-STANDARD.md`.)

## Format
Each item = an input-schema file + an output-schema file (JSON Schema or Zod) + a short README stating
the tool's purpose, whether it's read-only, and its error surface (what a caller gets back on
failure). This is the Tool-Contract Gate made literal: any tool without BOTH schemas fails vetting.

## Vetting
Standard gate, with the Tool-Contract Gate (input+output schema, read-only hint, stable error surface)
as a hard requirement, not a nice-to-have.

## Why this bucket exists
Found as a real gap 2026-07-12: `5DV-MCPz` assumes a running server; a large share of real
integrations are just "one function, call it, get typed data back" and don't need that overhead.
