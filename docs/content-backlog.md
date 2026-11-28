# Content Backlog (`agentic-reliability.com`)

> **Rule**: Work on **one post at a time**. Posts #3–#7 are intentionally parked here so ideas are never lost and never distract from shipping Post #1 and Post #2.

## Active Queue (Launch Series)

| # | Status | Working Title (EN / ZH) | Core Production Thesis (Desensitized) | Companion Asset |
| :--- | :--- | :--- | :--- | :--- |
| **01** | **ZH Draft v6 + Skill Ready** | *When LLM-as-a-Judge Lies* (working EN)<br>《当 LLM-as-a-Judge 开始说谎》 | Why a 93% automated judge score hid a 42%–73% reality (T0/T1 temporal misalignment, 49% adoption echo, noisy shadow critic + sparse feedback, denominator dropping, reach gap conflation) — and how to engineer a trustworthy automated audit pipeline with small-sample human calibration. | `skills/eval-reliability-audit/SKILL.md` (71 lines) |
| **02** | **Next Up** | *Fix-by-Replacement: Why Patching Agent Prompts and Fallbacks Leaves Failures Alive*<br>《别再给 Agent 打补丁了：一次“加兜底”留下的 24% 失败教训》 | Why layering fallback branches and `"do not X"` rules left 24% of new production runs hitting the exact same failure — and how replacing the broken path outright drove sustained week-over-week recovery. | Optional Fix-by-Replacement diff review checklist |

## Parked Ideas (Do Not Start Until #01 & #02 Ship)

| # | Topic | Core Production Evidence (Desensitized) |
| :--- | :--- | :--- |
| **03** | **Environment & Tool Noise Collapse** | When 80% of agent failures aren't the model: ~46KB fixed permission-noise per tool call, 94% disconnected targets in a registry, and shared test environments breaking autonomous verification. |
| **04** | **AI Value Axis & Dead Automations** | Lessons from 400+ unreviewed scheduled agent reports (<3% adoption): measuring real decision value instead of proxy bookkeeping metrics, and why scheduled inbox dumps are the wrong UX. |
| **05** | **Token Economics & Tiered Multi-Agent Orchestration** | Cost discipline after 100B+ tokens: separating Architect/Reviewer models from bulk executors, using cheaper tiers for bulk grading, and running minimal (1–3) decisive platform replays. |
| **06** | **Human-Agent Collaboration Friction** | 20-turn circuit breakers and 30-second boundary specs: cutting explicit rework/correction rates (from ~18% down) and avoiding 300-turn context rot. |
| **07** | **Change Management & Model Drift** | When zero lines of your repo changed and production still regressed: pinning and canarying upstream model snapshots, treating prompt/rubric/tool-schema edits as real production changes, and separating external drift from harness bugs when code rollback no longer restores behavior. |
