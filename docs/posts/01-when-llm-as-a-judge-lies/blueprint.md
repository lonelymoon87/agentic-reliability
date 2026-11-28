# Post 01 Blueprint (v4 — Approved Chinese Review Edition)

- **Chinese Working Title**: 《当生产级 Agent 的 LLM-as-a-Judge 开始说谎：93% 高分背后的真实可用率》
- **English Canonical Title**: *When Naive LLM-as-a-Judge Lies in Production: How a 93% Pass Rate Hid a 42%–73% Reality*
- **Target Audience**: Engineers and technical leads building, evaluating, or governing production AI agents (coding, customer support, data analysis, business workflows, operations).
- **Target Length**: ~2,800–3,200 Chinese chars / ~2,200–2,600 English words (~8 min read).
- **Workflow**: Draft full Chinese text first for fast editorial review → finalize both English canonical edition and Chinese edition.

---

## 1. Desensitized Evidence & Statistical Framing

| Evidence Item | Public Framing (Desensitized & Statistically Honest) | Purpose |
| :--- | :--- | :--- |
| **Workload Scale** | One production pipeline inside an internal multi-agent platform handling **~150 real production alerts/week** (100% coverage; median response 4 min, p90 7 min) | Grounded production credibility without exposing exact internal volume |
| **Core Contrast & Bounds** | Default single-score `LLM-as-a-Judge`: **93% pass** (mean 0.79)<br>Structured outcome audit (upper bound): **73% overall useful**<br>Independent non-reuse subset (lower bound): **42% useful** | Retain real empirical ratios for credibility; explicitly present `[42%, 73%]` as upper/lower bounds to address selection bias honestly |
| **False-High Judge Proof** | Agreement between default judge and outcome audit was only **78%**; multiple completely `not_useful` runs averaged **0.59**, including one `not_useful` run scored **0.86** and one `partially_useful` run scored **0.90** | Concrete proof that green dashboards hide silent failures |
| **Four Distortion Mechanisms** | ① Temporal leakage (grading `T0` first response against `T1` final closed state); ② **49%** adoption echo (nearly half of tickets reused the agent's findings); ③ Unanchored shadow critic flagged **~50%** of calls as `"needs revision"` and once graded a run off a single label-tool payload; ④ Explicit human feedback forms received **0** responses, alongside silent denominator dropping | Four real production failure modes rarely covered in synthetic benchmark discussions |
| **Engineered Replacement** | **Still 100% automated with LLMs (zero manual per-ticket grading)**, constrained by 4 engineering rails: full denominator + 3 binary checks (`direction / mechanism / action`) with veto hard-rails + independent blind spot-check on disagreements + isolated **25-case** real-incident replay (from **1,000+** resolved cases) and **55-case** behavioral eval suite | Practical, scalable blueprint without requiring unrealistic human grading |

---

## 2. Five-Section Structure

### Section 1: The Hook — 93% Green Lights vs. the Real Useful Rate (~250 chars)
- Open directly with the production snapshot (~150 real weekly tasks, default `LLM-as-a-Judge` reports **93% pass, mean 0.79**).
- Contrast with structured outcome auditing: **73% overall useful; 42% on the independent subset where humans did not reuse the agent's output; one completely wrong output scored 0.86.**
- Core thesis: *The most dangerous failure in production AI agents isn't an occasional hallucination—it's an evaluation dashboard that systematically tells you everything is fine.*

### Section 2: 30-Second Context Setup (Zero Curse of Knowledge, ~250 chars)
- Explain the system in plain, domain-neutral architecture terms:
  - An internal multi-agent platform supporting engineering and operations automation.
  - This case study examines a high-frequency production pipeline: when a real anomaly ticket opens, the agent gathers read-only logs, metrics, recent changes, and history within 4 minutes to post a first-pass root-cause analysis and next step; engineers then take over and close the ticket.
  - Initially evaluated with the industry's standard trio: ① post-close `LLM-as-a-Judge` extracting the human resolution as reference and scoring `0–1`; ② runtime unanchored shadow critic; ③ explicit human feedback form.
- Highlight structural isomorphism: **any async agent whose output is handed off to humans—coding PR agents, customer-support draft agents, data-analysis agents—shares this exact geometry.**

### Section 3: Four Structural Ways Naive LLM-as-a-Judge Lies (~900 chars)
1. **Temporal Leakage（评估时间穿越）**: Grading a `T0` alert-time judgment against a `T1` resolved final state. Reporting `"issue still active"` at `T0` gets penalized as contradicting `"resolved"` at `T1`.
2. **Adoption Echo（人机复读回声）**: In **49%** of tickets, tired engineers cited or reused the agent's 4-minute output. Grading against those human comments measures the agent's own echo. Acknowledge selection bias transparently: the non-reuse subset skews toward harder or rejected cases (`42%` is a strict lower bound; `73%` is an echo-inflated upper bound)—reading both together reveals the true band.
3. **Unanchored Critics & Zero-Response Forms（无锚点盲审与零回复表单）**: Shadow critic without ground truth flagged **~50%** as `"needs revision"` and once scored a run from a single label-tool return; human feedback forms collected literally **0** responses.
4. **Denominator Laundering & Reach Blindness（分母清洗与权限盲区混淆）**: Dropping unscored/ambiguous tasks inflates pass rates; conflating *reach gaps* (missing permissions/data sources) with *agent reasoning defects* wastes weeks tuning prompts for IAM gaps.

### Section 4: Engineering Trustworthy Automated Evals Without Grading by Hand (~750 chars)
- **State the core premise upfront**: At ~150 runs/week, humans cannot manually grade everything. **Our replacement pipeline is still LLM-graded**, but replaces a holistic `0–1` vibe score with 4 engineering rails:
  1. **Full Denominator Discipline**: Explicitly report `covered / gradable / ungradable / uncovered`—never silently drop rows.
  2. **Three Orthogonal Binary Checks + Veto Hard Rails**: Strictly grade against human outcomes posted *after* the agent across `Verdict × Mechanism × Action`; always report Overall (upper bound) alongside Independent Non-Reuse (lower bound); enforce non-negotiable hard rails (read-only boundary, no fabricated data / no causal story from empty sources, explicit evidence gaps) that veto any score.
  3. **Four-Way Disagreement Classification + Blind Cross-Check**: Every disagreement with the default judge is bucketed into `judge_bias`, `reach_gap`, `agent_defect`, or `grader_error`, and verified by an **independent blind spot-check subagent** that never sees the original grade.
  4. **Tiered Cadence & Telemetry Isolation**: Pre-release changes run a **55-case** behavioral suite + **25-case** read-only real replay (sampled from 1,000+ resolved cases) in an **isolated project** so eval replays never pollute live production SLO/cost metrics; weekly production audits attribute misses across 9 concrete layers to drive the next week's fixes.

### Section 5: Extending the Lens — What This Might Look Like in Other Agent Workflows (~450 chars)
*(Humble, peer-to-peer tone — optional checkpoints for other domains, not prescriptive dogma)*:

| Common Eval Pitfall | What It Can Look Like in Coding Agents | What It Can Look Like in Support / Ticket Agents | Optional Checkpoint Worth Inspecting |
| :--- | :--- | :--- | :--- |
| **Temporal Leakage** | Grading an initial PR against final code after a week of post-merge hotfixes | Grading a first triage reply against the final post-escalation resolution | Is the evaluation anchor locked to `T0` available context? |
| **Adoption Echo** | Fatigued reviewers clicking LGTM on AI PRs (high merge rate hiding subtle bugs) | Agents copy-pasting AI drafts (high adoption alongside rising reopen rates) | Can you view "human-rewritten / reopened / reverted" cases alongside overall pass rate? |
| **Unanchored Critics & Dead Forms** | Style-only LLM diff reviewers; developers ignoring thumbs-up/down buttons | Tone-only QA bots; customers closing chat without rating | Can you tie quality to implicit outcome signals (reverts, follow-up fixes, reopens)? |
| **Reach Blindness** | Missing private docs or cross-repo access blamed on weak coding ability | Missing order-API access blamed on inaccurate answers | Does attribution separate `reasoning/instruction defect` from `tool/permission gap`? |

- **Closing & Bridge to Post #2**: *Once the dashboard finally told the truth, we pushed a fast wave of fixes—and hit a second counterintuitive trap: patching and adding fallback branches still left 24% of new runs failing on the exact same bug. Next post: moving from patching to **Fix-by-Replacement**.*

---

## 3. Optional Companion Skill (`eval-reliability-audit/SKILL.md`)
- **Format**: Single cross-agent `SKILL.md` (<150 lines; works in Claude Code, Codex, Antigravity, Cursor).
- **Input**: User points their agent at their eval scripts, judge prompts, or sample eval JSONL.
- **Output**: A concise **6-check Pass/Fail Audit Table** (full denominator, `T0/T1` temporal check, human-echo upper/lower split, reach-gap separation, decomposed binary checks, replay telemetry isolation) referencing exact `file:line` locations with concrete replacement edits.
