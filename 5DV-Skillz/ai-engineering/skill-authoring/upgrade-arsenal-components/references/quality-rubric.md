# Arsenal component quality rubric

Use this rubric with `_5DV-COMPONENT-QUALITY-STANDARD.md`. Static checks provide a reproducible baseline; manual review decides whether a component is genuinely useful and safe.

## Score bands

| Score | Band | Meaning | Default action |
|---:|---|---|---|
| 90-100 | Ready | Clear, operational, verifiable, and maintainable | Preserve; make only evidence-backed refinements |
| 75-89 | Solid | Useful with limited gaps | Fix focused issues when adjacent work touches it |
| 55-74 | Average | Clear purpose but meaningful execution or verification gaps | Preferred uplift target |
| 30-54 | Weak | Ambiguous, incomplete, stale, or difficult to verify | Repair in a dedicated pass |
| 0-29 | Unsafe/broken candidate | Missing identity or severe integrity problems | Isolate, investigate, or quarantine; do not bulk-fix |

## Manual dimensions

Grade each dimension from 0 to 4. Record evidence, not impressions.

1. **Purpose and routing** — a shopping agent can distinguish this component from nearby alternatives.
2. **Operational completeness** — inputs, sequence, outputs, and stop conditions are executable.
3. **Correctness and currency** — claims, APIs, paths, and platform assumptions are verified or explicitly scoped.
4. **Safety and trust** — permissions, destructive actions, external input, secrets, and failure behavior are bounded.
5. **Verification** — success criteria and deterministic checks exist where practical.
6. **Portability** — platform-specific behavior is intentional, labeled, and paired with a usable fallback when appropriate.
7. **Maintainability** — content is cohesive, concise, progressively disclosed, and free of duplicated doctrine.
8. **Warehouse integrity** — taxonomy, provenance, licensing, variant identity, and catalog identity are preserved.

Convert the 32-point manual total to a percentage with `round(total / 32 * 100)`. Do not average the manual and static scores blindly. Explain material disagreement between them.

## Type-specific checks

### Skills

- Frontmatter name matches the job folder.
- Description primarily routes invocation and does not promise unsupported behavior.
- Workflow names concrete inputs, outputs, failure behavior, and verification.
- Relative references resolve; large detail lives in `references/` or deterministic scripts.
- Bundled scripts are executed or explicitly marked unverified.

### Agents, rules, commands, and prompts

- Role or instruction scope is specific and non-conflicting.
- Tool permissions match the task and do not assume unavailable harness features.
- Output contract and escalation behavior are explicit.
- Examples do not smuggle secrets, unsafe commands, or unverifiable claims.

### Hooks, tools, MCP configs, and workflows

- Inputs and outputs are typed or structurally defined.
- Errors, retries, timeouts, idempotency, and side effects are documented.
- Executable code receives focused tests and security review.
- Credentials remain external and logs avoid sensitive data.

### Guardrails, evals, memory, identity, and circuits

- The capability boundary is explicit and testable.
- False-positive/false-negative or bypass risks are acknowledged.
- Default behavior fails safely at the appropriate boundary.
- Measurement criteria and expected evidence are reproducible.

## Upgrade evidence

For each target record:

- path and catalog ID;
- reason selected;
- baseline static score and manual dimension notes;
- preserved invariants;
- exact improvements;
- focused checks and results;
- catalog regeneration result;
- residual risk and next action.
