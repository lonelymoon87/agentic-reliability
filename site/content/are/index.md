---
title: "Agent Reliability Engineering (ARE) v0.1"
description: "Reliability of agents, not by agents. A horizontal engineering framework for production AI agents: five broken SRE assumptions, the Model · Harness · Environment anatomy, and the Define → Build → Verify → Remediate loop."
draft: false
ShowToc: true
TocOpen: false
ShowReadingTime: true
ShowBreadCrumbs: true
---

> **Boundary:** `Reliability of agents, not by agents.` Using an agent to cover on-call is one problem; being on-call for an agent is another.

Over the past two years on-call, the ticket mix shifted. Routine SRE incidents triggered by traditional infrastructure became less frequent, while anomalies, misleading outputs, and debugging escalations caused by production AI agents grew steadily. On-call was simply the window where this became hard to miss. The underlying problem cuts across coding, customer support, data analysis, and multi-system business workflows: agents now sit on production critical paths as real dependencies and change producers.

In traditional SRE, the primary question is whether the service is up and behaving within bounds. With production agents, every underlying dependency can return `200 OK` and every dashboard can stay green while the system still fails at its job. You have to ask a different question: **did the delegated task actually succeed?** Agents are becoming an upstream layer of site reliability, and Agent Reliability Engineering (ARE) extends SRE to delegated task outcomes.

## Five SRE assumptions that break on agents

Standard SRE playbooks rely on five default assumptions that fail at once when a stochastic agent owns the execution path:

1. **Failures are reproducible.** Sampling variance and live external state mean re-running the exact same input can produce a completely different tool trajectory and conclusion.
2. **Health checks are binary.** Process liveness and HTTP `200 OK` are no longer enough. The hardest failure mode is silent distortion (`Fail-Plausible`): the call succeeds and the formatting looks polished, yet the output politely invents evidence or skips a required data source.
3. **Rollback stops the bleeding.** Even when zero lines change in your own repository, upstream model snapshot drift, a knowledge-base update, or a downstream tool schema change can drop output quality overnight. Reverting your own repo does not restore behavior.
4. **Stack traces point to the fault.** There is no crashing line number. A wrong conclusion often starts a dozen turns earlier with an empty tool return or polluted context, then surfaces only in the summary turn.
5. **Test oracles are deterministic.** Open-ended tasks have no single golden string to assert against, and even the automated gatekeeper (`LLM-as-a-Judge`) carries systematic biases of its own.

## System model and four-stage loop

Production incidents rarely trace back to model weights alone. A deployed agent is a coupled three-layer system, **`Model · Harness · Environment`**:

- **`Model`** sets the ceiling on reasoning, instruction adherence, and per-call cost.
- **`Harness`** owns prompt orchestration, tool contracts (`ACI`), context governance, state transitions, and deterministic guardrails.
- **`Environment`** covers external APIs, permission boundaries, live data state, and concurrent sources of change.

Across those three layers, ARE v0.1 organizes day-two reliability work into a four-stage loop (`Define → Build → Verify → Remediate`):

- **Define (contracts and budgets).** Pin down what counts as done first. Beyond accuracy, measure `cost per successful task`, counting retries, wasted-turn tokens, and human rework in the denominator. Map how long and how many turns a workflow can run before quality degrades (`horizon / endurance`). For long-horizon tasks, enforce four explicit handoff terminal states: `completed` (finished within contract), `safe_handoff` (hit a capability or permission boundary and handed back to a human with clean evidence), `failed` (stopped by a hard error or circuit breaker), and `outcome_unknown` (external state unconfirmed, never disguised as resolved).
- **Build (deterministic boundaries).** Give read-only exploration generous context, while gating side-effecting writes behind deterministic code, IAM isolation, or human approval. Tool returns must explicitly distinguish execution errors, empty queries, and permission blocks (`reach_gap`) so the model does not guess over an ambiguous receipt. Bring model swaps, prompt edits, and tool-contract upgrades under formal change management and model drift monitoring.
- **Verify (honest measurement and calibration).** Keep every incoming task in a single denominator, separating external reachability gaps (`reach_gap`) from internal defects (`agent_defect`). Run offline replays against isolated snapshots and dedicated namespaces, evaluate critical paths for multi-run consistency (`pass^k`), and calibrate automated judges periodically with small-sample blind human reviews.
- **Remediate (contain, replace, and gate regressions).** Incident response follows a strict fix hierarchy: `Retire or contain (turn off dead automations or tighten over-scoped permissions) > Fix-by-Replacement (rewrite the broken path outright) > Fix tools and harness > Patch prompts last`. Stop stacking `"do not X"` patches and layered fallbacks. Every postmortem must merge at least one regression eval case back into `Verify`; an incident is not closed without a regression gate.

## Why start with evaluation

Measurement comes before control. Once the measuring stick is skewed, every architecture rewrite, model upgrade, and cost optimization that follows flies blind. We ran into this firsthand: an automated production dashboard held steady at a `93%` usefulness rate, yet auditing real closed tickets after stripping out `T0/T1` temporal misalignment and a `49%` adoption echo (cases where humans copied the agent's text into their closure) put actual effectiveness at `42%–73%`. Calibrating the instrumentation comes before building control planes or trusting iteration loops, which is why the first field post on this site, [*When LLM-as-a-Judge Lies*](../posts/when-llm-as-a-judge-lies/index.md), starts with `LLM-as-a-Judge`.

## v0.1 status map

| Stage | Core engineering problem | Essays & companion assets | Status |
| :--- | :--- | :--- | :--- |
| **Define** | Success contracts, `cost per successful task`, `horizon / endurance`, four-state handoff semantics | Value-axis and long-horizon field notes | `open question` |
| **Build** | Deterministic harness boundaries, tool-contract denoising, change management and model drift | Environment & tool noise / model drift field notes | `open question` |
| **Verify** | Full-denominator accounting, `T0/T1` alignment, echo separation, small-sample calibration | [*When LLM-as-a-Judge Lies*](../posts/when-llm-as-a-judge-lies/index.md) (EN & ZH) | `shipped` |
| **Verify** | 6-check read-only audit protocol for production eval pipelines | [`skills/eval-reliability-audit`](https://github.com/lonelymoon87/agentic-reliability/blob/main/skills/eval-reliability-audit/SKILL.md) | `shipped` |
| **Remediate** | Three-layer attribution, fix hierarchy, and mandatory regression gate | [`skills/agent-incident-review`](https://github.com/lonelymoon87/agentic-reliability/blob/main/skills/agent-incident-review/SKILL.md) | `shipped` |
| **Remediate** | Replacing fragile fallbacks and prompt patches with `Fix-by-Replacement` | [Post #02: *Fix-by-Replacement*](https://github.com/lonelymoon87/agentic-reliability/blob/main/docs/content-backlog.md) | `queued` |

*Status vocabulary: `shipped` (live on the site or ready in the repository), `drafting` (draft written or in revision), `queued` (scheduled next in backlog), `open question` (problem scoped, not yet written).*

## Non-goals (v0.1)

- **No model pretraining, fine-tuning, or RL (Pretraining / SFT / RL).** Foundation models are treated as stochastic external production dependencies subject to upstream drift; the focus here is system-level engineering.
- **No adversarial security red-teaming or macro AI ethics governance.** Scope stays on execution reliability, failure attribution, and side-effect control under real business delegation.
- **No generic model leaderboards.** Public scores detached from a concrete `Harness`, permission model, and cost denominator do not guide production selection.
- **No monolithic AgentOps platform.** This project publishes production-tested methods and lightweight, cross-agent `SKILL.md` workflows.

## Changelog

- **v0.1 (2026-11)**: Established the `Reliability of agents, not by agents` boundary, five broken SRE assumptions, the `Model · Harness · Environment` system model, and the `Define → Build → Verify → Remediate` loop; shipped [*When LLM-as-a-Judge Lies*](../posts/when-llm-as-a-judge-lies/index.md) alongside the `eval-reliability-audit` and `agent-incident-review` companion skills.

---

For background on this site and its publishing format, see [About](../about/index.md). Source and companion skills live on [GitHub](https://github.com/lonelymoon87/agentic-reliability).
