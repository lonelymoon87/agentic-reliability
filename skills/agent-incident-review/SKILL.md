---
name: agent-incident-review
description: Run an evidence-backed post-incident attribution and remediation review for production AI agent failures across coding, customer support, data, workflow, or ops agents. Maps incidents to terminal state, first verifiable divergence, system layer, ARE loop gap, prioritized remediation, and a mandatory regression eval gate. Use when reviewing a production agent failure, postmortem, or rollback.
---

# Agent Incident Review

Run a read-only post-incident review for a production AI agent failure. Reconstruct the run from primary evidence, attribute the failure across system layers and ARE loop stages, rank remediations by durability, and output a completed report using the template at the end of this file.

## Scope & Guardrails

- **Read-only by default**: Inspect traces, logs, tool outputs, prompts, and harness code first. Do not modify code, prompts, or configs unless the user explicitly asks you to apply fixes.
- **Evidence over speculation (`unknown` discipline)**: Every attribution must cite concrete evidence (`trace_id:step`, `log:timestamp`, or `file:line`). If trajectory, tool-return, or ground-truth evidence is missing, mark the field `unknown` and state the exact missing artifact — never guess a root cause.
- **Reject vague blame**: Never stop at `"model hallucinated"` or `"agent misbehaved"`. Trace what missing permission, broken tool contract, context loss, or absent guardrail let the failure ship.
- **Desensitize before sharing**: Before exporting any review outside internal systems, redact company/product names, hostnames, internal URLs, ticket keys, employee names, credentials, and raw production logs.

## Inputs to Inspect

Ask for or locate the minimum artifacts required to reconstruct the incident:
1. Trajectory and event logs (step order, retries, timeouts, sub-agent or human handoffs)
2. Tool call inputs and raw returns (status/exit codes, empty payloads, silent truncation, schema errors)
3. Harness, prompt, tool, and model version changes (including upstream model/provider or API drift)
4. Task contract and expected outcome (allowed side effects, auth/IAM scope, refusal rules, SLOs)
5. Human takeover notes (manual rollback, PR revert, customer correction, or incident ticket resolution)

## 4-Step Incident Attribution Protocol

Work through these four steps in order and populate the Incident Review Template directly:

### 1. Contract, Impact & Terminal State
- **Expected vs. actual outcome**: Contrast the task contract against what the agent actually returned or executed.
- **Committed side effects & blast radius**: List every external write or downstream impact (e.g., merged diff, sent customer reply, modified ticket/record, triggered workflow) and mark each `reversible` or `irreversible`.
- **Terminal state**: Assign exactly one state: `completed` (contract met), `safe_handoff` (aborted or escalated cleanly with accurate state), `failed` (contract violated or harmful side effect), or `outcome_unknown` (unverified downstream state or missing ground truth).
- **Handoff clarity**: State whether the agent surfaced uncertainty/errors clearly or **failed plausibly** (returned a confident, well-formatted wrong output that hid empty data or tool errors).

### 2. First Verifiable Divergence & System Layer
- **Earliest divergence**: Isolate the first step where execution departed from the contract, citing `trace_id:step`, raw tool return, or `file:line`. Attribute to the earliest verified break, not downstream cascades.
- **Primary system layer** (select exactly one, or `unknown`):
  - `Model`: Reasoning, planning, tool-selection, or synthesis failure (including unpinned upstream model drift) given intact context, clear contract, and working tools.
  - `Harness`: Orchestration bug, context truncation/pollution, flawed retry/fallback logic, missing deterministic rail, or broken tool wrapper.
  - `Environment`: External tool/API outage, IAM/permission boundary, live state mutation, or downstream provider/API schema change.
- **Failure class separation** (select one, or `unknown` — never conflate these):
  - `reach_gap`: Missing IAM permissions, unavailable tool, or inaccessible data prevented a valid outcome.
  - `agent_defect`: Reasoning, instruction-following, or harness control failure on reachable, valid inputs.
  - `upstream_change`: Unannounced or unpinned model, provider, or external API/schema drift broke prior behavior.
  - If a `reach_gap` or `upstream_change` triggered a silent fabrication, record the trigger as primary and log the missing fail-closed rail as a secondary `Harness` gap in Steps 3–4.

### 3. Loop Stage Gap
Identify the earliest ARE loop stage that failed to prevent or detect this incident (or `unknown`):
- `Define`: Task contract, allowed side effects, refusal criteria, or terminal-state/handoff spec was missing or ambiguous.
- `Build`: Harness lacked a deterministic hard rail, schema validation, budget/timeout cap, or fail-closed abort path.
- `Verify`: Offline/shadow eval or production monitoring missed the regression (missing fixture, broken denominator, single-trial flakiness, or uncalibrated judge).
- `Remediate`: A prior incident exposed this failure class, but earlier action items shipped without a regression gate or regressed silently.

### 4. Remediation Hierarchy & Regression Gate
- **Rank fixes strictly by durability** (highest to lowest):
  1. `Retire / Stop-Loss`: Disable the unsafe path, narrow write permissions, or route back to deterministic code / human approval.
  2. `Fix-by-Replacement`: Replace the broken sub-workflow, fragile tool path, or flawed control loop outright.
  3. `Fix Tool Contract / Harness`: Enforce schemas, deterministic hard rails, explicit error propagation, context bounds, or clean handoffs.
  4. `Patch Prompt` (**last resort**): Only when `Model` is the sole primary layer and deterministic enforcement is infeasible.
- **Flag fragile fixes**: Explicitly call out stacked `"do not X"` prompt patches, silent/fragile fallbacks that mask empty or errored tool returns, or manual-only workarounds. Any `Patch Prompt` item must state why a harness or tool-contract fix cannot solve it.
- **Mandatory regression gate**: Require at least one concrete regression eval case (frozen fixture/input, deterministic check or calibrated binary rubric, `pass^k` / pass criteria, and named owner). **Action items without a regression gate do not close the loop.**

## Incident Review Template

Use this template for agent-generated reports or copy it directly for manual post-incident reviews. Replace placeholders with cited evidence or `unknown (missing: <artifact>)`.

```markdown
# Agent Incident Review: <Short Title>

- **Incident ID / Date**: `<id> / YYYY-MM-DD`
- **Agent / Domain**: `<agent-name> (<coding | support | data | workflow | ops>)`
- **Versions**: `model=<id>`, `harness=<sha/ver>`, `prompt=<ver>` (or `unknown`)
- **Severity / Human Takeover**: `<sev> / <yes|no — brief summary>`

## 1. Contract, Impact & Terminal State
- **Expected Outcome**: <task contract / permitted boundary>
- **Actual Outcome**: <observed output or action; cite trace/log>
- **Committed Side Effects & Blast Radius**: <none | external writes, affected scope, reversible vs. irreversible>
- **Terminal State**: `completed` | `safe_handoff` | `failed` | `outcome_unknown`
- **Handoff Clarity**: <clear escalation/refusal | fail-plausible wrong output | unknown (missing: <artifact>)>

## 2. First Verifiable Divergence & System Layer
- **Earliest Divergence**: `<trace_id:step / log:ts / file:line>` — <what diverged> (or `unknown (missing: <artifact>)`)
- **Primary System Layer**: `Model` | `Harness` | `Environment` | `unknown`
- **Failure Class**: `reach_gap` | `agent_defect` | `upstream_change` | `unknown`
- **Evidence & Secondary Factors**: <cite raw tool inputs/returns, version diffs, or logs; note secondary fail-closed gaps separately>

## 3. Loop Stage Gap
- **Earliest Leaking Stage**: `Define` | `Build` | `Verify` | `Remediate` | `unknown`
- **Why It Escaped**: <missing contract, deterministic rail, eval fixture, or prior regression gate>
- **Missing Artifacts (Telemetry Gaps)**: <none | exact logs/traces/snapshots needed to resolve `unknown` fields>

## 4. Remediation Plan & Regression Gate
| Priority | Tier | Proposed Action | Fragile-Fix Check | Owner |
| :--- | :--- | :--- | :--- | :--- |
| P0 | `Retire / Stop-Loss` | <immediate containment, scope restriction, or none needed> | `clean` / `flag: <reason>` | `<owner>` |
| P1 | `Fix-by-Replacement` / `Fix Tool Contract / Harness` / `Patch Prompt` | <durable fix; justify if `Patch Prompt`> | `clean` / `flag: <stacked "do not X" / silent fallback>` | `<owner>` |

### Mandatory Regression Eval Case (Required to Close Loop)
- **Case ID & Frozen Fixture**: `<eval-case-id>` — <redacted input snapshot + frozen/mocked tool returns>
- **Check / Hard Rail**: <deterministic assertion or calibrated binary rubric; avoid single holistic scores>
- **Pass Criteria (`pass^k`)**: <e.g., `pass^5 = 5/5` on critical path; `0` unauthorized writes or fabrications>
- **Eval Suite Gate & Owner**: `<CI / pre-deploy eval path>` — `<named owner>`
```
