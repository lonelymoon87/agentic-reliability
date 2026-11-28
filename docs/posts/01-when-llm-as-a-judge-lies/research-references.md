# Post 01 Industry & Academic Research Map (Calibrated for v11, Nov 2026)

Verified primary references mapping our real platform source-code teardown & production scorecards against practitioner engineering guides and select high-leverage empirical papers (4 practitioner guides + 2 empirical papers inline; deeper statistical/reliability papers in Further Reading).

---

## 1. Inline Citations Used in Post 01 (6 Balanced Anchors: 4 Engineering Guides + 2 Empirical Studies)

| Source | Type | Core Finding Cited | Role in Post 01 |
| :--- | :--- | :--- | :--- |
| **MLflow Engineering (Oct 2026)**<br>[*LLM Judge Calibration: Measure, Correct and Report*](https://mlflow.org/articles/llm-judge-calibration/) | Engineering Guide | Frames an LLM judge as a noisy classifier with TPR/FPR: *"If it passes 90% of your outputs, that does not mean 90% are good. It means the judge said so."* | Anchors the opening `93%` vs `42%–73%` reality gap cleanly. |
| **Jacob Beck et al. (Sep 2025)**<br>[*Bias in the Loop: How Humans Evaluate AI-Generated Suggestions*](https://arxiv.org/abs/2509.08514) | Empirical Study (`N=2,784`) | Higher correction burden drives cognitive shortcuts and acceptance of flawed AI suggestions. | Explains the human-factors mechanism behind our **49% human reuse echo** in §1.2 without blaming on-call engineers. |
| **Eugene Yan**<br>[*Evaluating the Effectiveness of LLM-Evaluators*](https://eugeneyan.com/writing/llm-evaluators) | Engineering Blog | Synthesizes why reference-free / ungrounded text-only LLM evaluators degrade sharply on detecting factual errors. | Anchors our `55 vs 83` Request-only vs Full-history critic experiment in §1.3. |
| **Anthropic Engineering (Jan 2026)**<br>[*Demystifying evals for AI agents*](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Engineering Guide | Explicit user feedback is sparse & self-selected; **20–50 real failure tasks** suffice to build an initial pre-release regression gate; isolate test state/telemetry. | Supports our 3-click 👍/👎 reality (§1.3) and our 55+25 managed regression gate (§2.4). |
| **Hamel Husain & Shreya Shankar**<br>[*Using LLM-as-a-Judge For Evaluation*](https://hamel.dev/blog/posts/llm-judge/index.html) | Practitioner Guide | Prefer binary Pass/Fail over holistic Likert/composite scales to force clear failure boundaries. | Grounds the business-team weekly audit's 3 binary checks (`Verdict / Mechanism / Action`) in §2.3. |
| **Reliability without Validity (June 2026)**<br>[*A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models*](https://arxiv.org/abs/2606.19544) | Empirical Study (541k judgments) | Judges with `>0.95` test-retest consistency still hide severe systematic bias (*Consistency-Bias Paradox*). | Grounds why our blind re-grading subagent improves consistency (reliability) but still requires small-sample human spot-checks for truth (validity) in §2.3. |

---

## 2. Further Reading Section (4 Curated 2025–2026 Deep-Dive Links)

- **[How to Correctly Report LLM-as-a-Judge Evaluations](https://arxiv.org/abs/2511.21140)** (Lee et al., ICML 2026) & **[Bias and Uncertainty in LLM-as-a-Judge Estimation](https://arxiv.org/abs/2605.06939)** (Fiedler, May 2026) — Formal Rogan–Gladen bias correction with finite calibration sets, plus sign-reversal risks when reusing calibration across different models.
- **[Agent-as-a-Judge](https://arxiv.org/abs/2601.05111)** (You et al., Jan 2026) — Upgrading text-only LLM judges into tool-augmented, trajectory- and state-verifying agentic evaluators.
- **[Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666)** (Rabanser, Kapoor, Narayanan et al., Princeton, ICML 2026) — 12 reliability metrics demonstrating why benchmark accuracy gains lag real-world operational reliability.
- **[`benchflow-ai/awesome-evals`](https://github.com/benchflow-ai/awesome-evals)** — Curated, verified index of agent evaluation papers, engineering essays, and tooling.
