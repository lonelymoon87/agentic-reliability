# Horizontal ARE Reference Canon (`agentic-reliability.com`)

> Global reference map of verified primary papers, engineering guides, and benchmarks across **Horizontal Agent Reliability Engineering (ARE)** — applicable across coding, customer support, enterprise SaaS workflows, data analysis, and autonomous business operations (distinct from narrow vertical `AIOps`).
>
> **Editorial & Freshness Rule (Updated Nov 2026)**: Prioritize **2025–2026 frontier evidence** and ruthlessly prune superseded early-model baselines (2023–2024 papers are retained *only* where they establish a timeless statistical theorem or core mechanism such as `PPI`, `ACI`, `Criteria Drift`, or `pass^k`, never for obsolete GPT-4/4o absolute scores). Use these sources to pressure-test claims, sharpen mechanisms, and design reusable Skills/audits—never dump academic citations just to pad a production essay.

---

## Pillar 1: Deterministic vs. Stochastic Harness Design & Failure Taxonomies
*When to use: Reviewing workflow orchestration, multi-agent splits, state transitions, and `Fix-by-Replacement` vs. prompt patching.*

- **Science of Agent Reliability**: Rabanser, Kapoor, Narayanan et al., [*Towards a Science of AI Agent Reliability*](https://arxiv.org/abs/2602.16666) (Princeton, ICML 2026) — 12 metrics across Consistency, Robustness, Predictability, and Safety; shows raw model capability gains do not automatically translate into production reliability.
- **Multi-Agent Failure Modes (`MAST`)**: Cemri, Pan, Zaharia, Stoica et al., [*Why Do Multi-Agent LLM Systems Fail?*](https://arxiv.org/abs/2503.13657) (UC Berkeley, NeurIPS 2025) — 14 failure modes across System Design (44.2%), Inter-Agent Misalignment (32.3%), and Task Verification (23.5%).
- **2026 Harness Engineering Studies**:
  - Barbaste et al., [*Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems*](https://arxiv.org/abs/2609.00006) (Sep 2026)
  - Fan et al., [*An Empirical Study of Harness Design for Coding Agents*](https://arxiv.org/abs/2609.20804) (Sep 2026)
  - Dhage, [*Harness Engineering for Predictable Agentic Systems: An Empirical Study of Deterministic Execution Constraints*](https://arxiv.org/abs/2608.26197) (Aug 2026) — FSM control + schema-validated structured planning gates before tool execution.
  - Ning et al., [*Code as Agent Harness: Toward Executable, Verifiable, and Stateful Agent Systems*](https://arxiv.org/abs/2605.18747) (May 2026)
- **Frontier Lab Harness Guides & Patterns**:
  - Anthropic Engineering, [*Building Effective Agents*](https://www.anthropic.com/research/building-effective-agents), [*Effective Harnesses for Long-Running Agents*](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents), [*Harness Design for Long-Running Apps*](https://www.anthropic.com/engineering/harness-design-for-long-running-apps), & [*How We Built Our Multi-Agent Research System*](https://www.anthropic.com/engineering/how-we-built-our-multi-agent-research-system)
  - Cognition AI (Walden Yan), [*Don't Build Multi-Agents*](https://cognition.ai/blog/dont-build-multi-agents) (context-sharing counter-thesis to naive multi-agent splits)
  - OpenAI, [*Harness Engineering*](https://openai.com/index/harness-engineering/) (Maps over Manuals, ephemeral sandboxes, state snapshots)
  - Dex Horthy (HumanLayer), [*12-Factor Agents*](https://github.com/humanlayer/12-factor-agents) & `statepilot` (fail-closed deterministic state-machine guards)

---

## Pillar 2: Tool Interfaces (`ACI`), Runtime Guardrails & Silent Failure Defense
*When to use: Auditing tool schemas, error/empty returns, environment noise, permissions (`reach gap`), and runtime blast-radius controls.*

- **Silent Runtime Fabrication (`"Fail-Plausible"`)**: [*When Errors Become Narratives: A Longitudinal Taxonomy of Silent Failures in a Production LLM Agent Runtime*](https://arxiv.org/abs/2606.14589) (2026) — Class D failures where agents translate tool/platform errors or empty returns into fluent, deceptive causal stories.
- **Tool & Infrastructure Noise**:
  - Anthropic Engineering, [*Quantifying Infrastructure Noise in Agentic Coding Evals*](https://www.anthropic.com/engineering/quantifying-infrastructure-noise-in-agentic-coding-evals) & [*Writing Effective Tools for Agents*](https://www.anthropic.com/engineering/writing-effective-tools-for-agents)
  - Yang et al., [*SWE-agent: Agent-Computer Interfaces (ACI)*](https://arxiv.org/abs/2405.15793) (Princeton) & [*When Agents Fail to Act: Tool Invocation Reliability*](https://arxiv.org/abs/2601.16280) (2026)
- **Runtime Guardrails & Security Boundaries**:
  - Simon Willison, [*The Lethal Trifecta for AI Agents*](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) (private data + untrusted input + external communication)
  - [*Agent-C: Enforcing Temporal Constraints*](https://arxiv.org/abs/2512.23738) (hard runtime sequence guarantees) & [*Safiron: Pre-Execution Plan Guardrails*](https://arxiv.org/abs/2510.08288)

---

## Pillar 3: Context Physics, `AgentOps` Observability & Human-Agent Interaction
*When to use: Diagnosing long-horizon degradation, token economics, trace design, and async human-in-the-loop UX.*

- **Context Degradation & Curation**:
  - Chroma Research, [*Context Rot: How Increasing Input Tokens Impacts LLM Performance*](https://research.trychroma.com/context-rot)
  - Anthropic Engineering, [*Effective Context Engineering for AI Agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - [*Agentic Context Engineering (ACE)*](https://arxiv.org/abs/2510.04618) (2025)
- **Observability, Fault Injection & Async UX**:
  - [*OpenTelemetry GenAI Semantic Conventions*](https://github.com/open-telemetry/semantic-conventions-genai), [*AgentTrace*](https://arxiv.org/abs/2602.10133) (2026), & [*Observability and Fault Injection for Multi-Agent Systems*](https://arxiv.org/abs/2608.24271) (2026)
  - Harrison Chase, [*Introducing Ambient Agents*](https://blog.langchain.dev/introducing-ambient-agents/) (notify / question / review UX vs. dead scheduled inbox dumps)
  - Kapoor et al., [*AI Agents That Matter*](https://arxiv.org/abs/2407.01502) & [*Holistic Agent Leaderboard (HAL)*](https://arxiv.org/abs/2510.11977) (cost-vs-reliability Pareto analysis)

---

## Pillar 4: Closed-Loop Evaluation, `pass^k` Consistency & Judge Calibration
*When to use: Designing pre-release gates, production audit pipelines, binary rubrics, and calibrated `LLM-as-a-Judge` systems.*

- **Consistency Metrics & Stateful Benchmarks**:
  - Yao et al. (Sierra), [*τ-bench*](https://arxiv.org/abs/2406.12045) (introduces **`pass^k`** multi-trial consistency vs. `pass@k`) & [*τ²-bench*](https://arxiv.org/abs/2506.07982) (dual-control shared state)
  - Zhu et al., [*Establishing Best Practices for Building Rigorous Agentic Benchmarks (ABC)*](https://arxiv.org/abs/2507.02825) & [*Terminal-Bench 2.1: Benchmarks as Software*](https://arxiv.org/abs/2611.08417) (2026)
- **Judge Biases, Human Echo & Statistical Calibration**:
  - Anthropic Engineering, [*Demystifying Evals for AI Agents*](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
  - MLflow Engineering, [*LLM Judge Calibration: Measure, Correct and Report*](https://mlflow.org/articles/llm-judge-calibration/) (2026)
  - Lee et al., [*How to Correctly Report LLM-as-a-Judge Evaluations*](https://arxiv.org/abs/2511.21140) (ICML 2026) & Angelopoulos et al., [*Prediction-Powered Inference (PPI)*](https://arxiv.org/abs/2301.09633)
  - [*Reliability without Validity*](https://arxiv.org/abs/2606.19544) (2026, 541k judgments), [*Mitigating Agreeableness Bias*](https://arxiv.org/abs/2510.11822) (True Negative blindness), [*Bias and Uncertainty in Judge Estimation*](https://arxiv.org/abs/2605.06939) (sign-reversal under distribution shift), & [*CaLLM Multicalibration*](https://arxiv.org/abs/2610.12707)
  - Beck et al., [*Bias in the Loop*](https://arxiv.org/abs/2509.08514) ($N=2,784$ human automation bias / adoption echo)
  - Shankar et al., [*Who Validates the Validators? (EvalGen)*](https://arxiv.org/abs/2404.12272) (*Criteria Drift*), Eugene Yan [*LLM-Evaluators*](https://eugeneyan.com/writing/llm-evaluators/), & Hamel Husain [*LLM-as-a-Judge Guide*](https://hamel.dev/blog/posts/llm-judge/index.html)
