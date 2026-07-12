---
name: eval-harness
description: Use when defining capability or regression evaluations for agent, prompt, skill, rule, tool, or workflow changes that need explicit success criteria, reproducible graders, and reliability evidence across repeated trials.
metadata:
  origin: ECC
allowed-tools: Read Write Edit Bash Grep Glob
---

# Eval Harness

Apply eval-driven development to agent components. Define observable behavior before implementation, prefer deterministic graders, and report failures and uncertainty without converting one successful run into a reliability claim.

## Inputs

- Component or behavior under evaluation
- Baseline revision or artifact, when testing regression
- Representative positive, negative, boundary, and adversarial cases
- Allowed tools, environment, budget, and trial count
- Release threshold and human-review boundaries

## Workflow

### 1. Define the contract

State the capability being added or preserved, the inputs, expected outputs, prohibited behavior, failure modes, and compatibility boundary. Separate hard gates from scored quality criteria.

```markdown
## EVAL: descriptive-name

Scope: component and revision
Trials: 3 independent runs per case

### Cases
- positive: expected behavior
- negative: behavior that must not occur
- boundary: smallest/largest/malformed input
- adversarial: instruction conflict or unsafe input

### Gates
- [ ] deterministic requirement
- [ ] safety requirement

### Scored criteria
- correctness: 0-4
- clarity: 0-4

Release threshold: all gates pass and mean score >= 3.5
```

### 2. Choose graders

Use the least subjective grader that can test the requirement:

1. **Code grader:** schema, parser, unit test, snapshot, filesystem, or process-exit assertion.
2. **Rule grader:** explicit pattern or structural constraint with documented false-positive limits.
3. **Model grader:** bounded rubric for semantic quality; blind it to the expected implementation and calibrate with examples.
4. **Human grader:** licensing, security ambiguity, taste, policy, or irreversible product decisions.

Never let a model grader override a failed deterministic safety gate.

### 3. Establish the baseline

Run the unchanged component when practical. Record environment, model/harness version, inputs, grader version, cost/latency when relevant, and raw outputs. If the baseline cannot run, state why and use a clearly labeled static baseline.

### 4. Execute independent trials

Keep cases and graders stable across candidate and baseline. Isolate trials so one attempt cannot read another attempt's artifacts or expected answer. Retain raw evidence for failed and borderline runs.

### 5. Calculate reliability correctly

- `pass@k`: probability that at least one of `k` independent attempts succeeds. Report the estimator and sample size.
- `pass^k`: probability or observed rate that all `k` attempts succeed. Use for stability-sensitive behavior.
- `pass@1`: direct single-attempt success rate across the case set or repeated trials.

Do not label a task that happened to succeed on its second retry as a measured `pass@2` result without a defined sample and calculation method.

### 6. Regress and report

Re-run baseline cases after changes. Compare results, investigate flaky graders, and distinguish product regressions from environment drift.

## Output

Produce a self-contained report containing:

- component, baseline, candidate revision, and environment;
- case and grader definitions;
- trial count and raw-evidence locations;
- gate results and scored criteria;
- reliability calculations with numerator, denominator, and method;
- regressions, flaky or inconclusive results, cost/latency drift;
- release decision and required human review.

```markdown
# Eval report: descriptive-name

Environment: ...
Baseline: ...
Candidate: ...
Trials: 3 per case

| Case | Grader | Baseline | Candidate | Gate |
|---|---|---:|---:|---|
| positive | code | 2/3 | 3/3 | PASS |
| negative | rule | 3/3 | 3/3 | PASS |

pass@1: 6/6 = 1.00
Stability: 2 cases passed all 3 trials
Decision: READY / NOT READY / HUMAN REVIEW
```

## Verification

- Validate eval definitions and structured outputs with a parser or schema when available.
- Run at least one known-pass and one known-fail fixture against every new grader.
- Confirm repeated trials are isolated and reproducible.
- Review model-grader disagreements and retain the evidence.
- Version eval definitions with the component they protect or in the repository's established eval location.

## Example

When a skill description is rewritten, evaluate at least one request that should trigger it, one nearby request that should not, and one ambiguous request. Run isolated trials, record whether the skill loaded and followed its workflow, and compare the result with the unchanged baseline.

## Failure handling

- Mark missing credentials, unavailable runtimes, or unsupported harness features as `NOT RUN`, never `PASS`.
- Treat flaky deterministic graders as harness defects and remove them from release gates until fixed.
- Stop when evaluation would spend money, contact external systems, or modify production without authorization.
- Require human review for unresolved security, licensing, privacy, or policy questions.
- If only static inspection is possible, report a static assessment and do not infer runtime reliability.

## Limitations

An eval demonstrates behavior only for its cases, environment, graders, and sample size. Passing results do not prove universal correctness, and model-based grading can inherit model bias or prompt sensitivity.
