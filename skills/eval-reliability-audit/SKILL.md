---
name: eval-reliability-audit
description: Audit production AI agent evaluation scripts, LLM-as-a-Judge prompts, and sample eval JSONL/reports for six structural reliability failure modes (denominator dropping, T0/T1 temporal misalignment, adoption echo, reach-gap conflation, uncalibrated holistic scoring, and replay telemetry contamination). Use when reviewing or hardening an agent evaluation pipeline.
---

# Eval Reliability Audit

Run a read-only reliability audit against a production AI agent evaluation pipeline (judge prompts, grading scripts, replay harnesses, or sample eval JSONL/reports). Produce an evidence-backed 6-check Pass/Fail table with exact `file:line` references and concrete replacement edits.

## Scope & Guardrails

- **Read-only by default**: Inspect and report first. Do not modify files unless the user explicitly asks you to apply fixes.
- **No fabricated findings**: Every `PASS` or `FAIL` must cite exact `file:line` evidence from inspected files. If an artifact is not provided (for example, no replay runner was shared), mark the check `N/A` and state what file is needed to verify it.
- **Keep it concrete**: Propose minimal, drop-in replacement edits rather than broad framework rewrites.

## Inputs to Inspect

Ask for or locate the relevant files in the workspace:
1. Judge prompt(s) and rubric definitions
2. Eval/aggregation scripts (denominator math, filtering, report generation)
3. Replay harness or CI eval runner config (project/namespace/telemetry wiring)
4. Optional sample eval JSONL or weekly audit report (5–20 rows is enough)

## 6-Check Audit Protocol

Inspect each target artifact against these six checks in order:

### 1. Full Denominator Accounting
- **Look for**: Inconsistent denominators across scripts/metrics, silent dropping of `null`, `error`, `ungradable`, or `skipped` rows before computing pass rates (e.g., `df.dropna()`, filtering `if score is not None`), or hiding triggered timeouts/errors in `uncovered`.
- **Pass criteria**: All metrics share one full denominator accounting for `uncovered` and `covered` (`gradable` + `ungradable`) summing to 100% of in-scope tasks; triggered timeouts/errors with no valid output are scored as failures inside `gradable`, and the judge has an explicit `ungradable` / `unknown` escape hatch for missing ground truth.

### 2. Temporal Alignment (`T0` vs. `T1`)
- **Look for**: Judge prompts comparing an agent's `T0` initial output against a `T1` final closed/resolved state without separating time-invariant causal facts from evolving system state (e.g., penalizing `"issue still active"` at `T0` because the ticket closed as `"resolved"` at `T1`).
- **Pass criteria**: Prompt uses human findings posted *after* the agent's response only to verify time-invariant claims (e.g., direction, mechanism, actionable next step) of the `T0` output — never compares `T1` end state (`resolved`/`closed`) against valid `T0` status observations.

### 3. Adoption Echo Split (Upper / Lower Bounds)
- **Look for**: Post-hoc evals using human final comments, PR merges, or ticket closures as ground truth when humans may have reused the agent's output, while reporting only a single blended pass rate.
- **Detection signals**: High text overlap between agent output and later human text, explicit quotes/citations, or copy-paste markers.
- **Pass criteria**: Pipeline flags human reuse/echo (or tracks downstream negative signals such as reopens, reverts, heavy rewrites) and reports an **overall upper bound** alongside a **strict independent non-reuse lower bound**, while monitoring the reused subset for endogenous adoption drift.

### 4. Reach Gap vs. Agent Defect Separation
- **Look for**: System failure classification that lumps missing permissions, broken tools, or unreachable data sources together with model reasoning or instruction-following defects.
- **Pass criteria**: Failure taxonomy separates `reach_gap` (missing data/IAM/tool access) from `agent_defect` (reasoning/instruction/orchestration failure) across all failed runs, and tracks evaluator errors (`grader_error`) separately.

### 5. Decomposed Checks, Deterministic Hard Rails & Judge Calibration
- **Look for**: Holistic single-score grading (`0–1`, `1–5`), unanchored runtime critics without ground truth, relying on LLM judges for objective checks that deterministic code should enforce, or trusting an uncalibrated LLM judge (including LLM-checking-LLM with zero human ground truth).
- **Pass criteria**:
  - Scoring uses clearly bounded binary Pass/Fail checks (e.g., `Verdict`, `Mechanism`, `Action`) plus domain-appropriate hard-fail guardrails (e.g., unauthorized write attempts, empty- or degraded-source fabrication, undisclosed evidence gaps) enforced by deterministic code/IAM wherever objective.
  - Evaluator quality is calibrated via periodic small-sample human spot-checks (re-calibrated after model or rubric switches, and optionally used for statistical bias correction), supplemented by blind re-grading (hiding first-pass verdicts/rationales) on sampled or high-risk runs.

### 6. Replay State & Telemetry Isolation
- **Look for**: Offline eval suites or historical replays executing against mutable live production state, sharing live SLO/latency/cost telemetry tags, writing to production systems, or treating single-run small-sample fluctuations/timeouts as reliable regression signal.
- **Pass criteria**: Replays run read-only against frozen snapshots or isolated historical fixtures in a dedicated non-prod project/namespace so eval runs stay reproducible and cannot contaminate live SLO or cost dashboards, with multi-trial consistency checks (`pass^k`) on critical/flaky cases and explicit timeout hygiene.

## Required Output Format

Return your audit in exactly two compact sections:

### 1. Audit Summary Table

| # | Check | Status | Evidence (`file:line`) | Concrete Replacement Fix |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Full Denominator Accounting | `PASS` / `FAIL` / `N/A` | `path:line` | One-line actionable change |
| 2 | Temporal Alignment (`T0` vs `T1`) | `PASS` / `FAIL` / `N/A` | `path:line` | One-line actionable change |
| 3 | Adoption Echo Split (Upper/Lower) | `PASS` / `FAIL` / `N/A` | `path:line` | One-line actionable change |
| 4 | Reach Gap vs. Agent Defect Separation | `PASS` / `FAIL` / `N/A` | `path:line` | One-line actionable change |
| 5 | Decomposed Checks, Hard Rails & Calibration | `PASS` / `FAIL` / `N/A` | `path:line` | One-line actionable change |
| 6 | Replay State & Telemetry Isolation | `PASS` / `FAIL` / `N/A` | `path:line` | One-line actionable change |

### 2. Top Replacement Edits (Max 3)
For the highest-impact `FAIL` items (at most 3), provide exact `file:line` targets and concise, drop-in replacement snippets (prompt blocks, schema fields, or aggregation logic). End by listing any `N/A` checks and the exact file needed to verify them.
