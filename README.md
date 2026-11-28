# Agentic Reliability

English | [中文总纲 (ARE v0.1)](site/content/are/index.zh.md) · [中文首发案例](site/content/posts/when-llm-as-a-judge-lies/index.zh.md)

Live site: [agentic-reliability.com](https://agentic-reliability.com) ([中文](https://agentic-reliability.com/zh/)) · Agent feeds: [`/llms.txt`](https://agentic-reliability.com/llms.txt) · per-post `.md` twins · [RSS](https://agentic-reliability.com/index.xml)

Every underlying service returned `200 OK`, and the automated `LLM-as-a-Judge` dashboard reported a **93%** useful rate across ~150 closed production tickets a week. Re-auditing those tickets one by one against real root causes, after stripping `T0`/`T1` temporal misalignment and **49%** human-reuse echo, put actual usefulness at **42%–73%**.

**Reliability of agents, not by agents.** Agent Reliability Engineering (ARE) is a horizontal discipline for keeping production AI agents measurable, bounded, and recoverable across coding, customer support, data analysis, SaaS workflows, and operations (distinct from vertical AIOps; incident triage is one workload case study, not the boundary). This repo starts with evaluation for one reason: *measurement before control*.

- **Read Case Study #01**: [*When LLM-as-a-Judge Lies*](site/content/posts/when-llm-as-a-judge-lies/index.md) ([中文](site/content/posts/when-llm-as-a-judge-lies/index.zh.md)) — the four structural distortions behind that 93% dashboard and the layered dual-track evaluation architecture that replaced it.
- **Try the Audit Skill (10s Zero-Key Fixture)**: Run [`eval-reliability-audit`](skills/eval-reliability-audit/SKILL.md) against the 43-line synthetic fixture in [`examples/broken-eval-fixture/`](#zero-key-synthetic-fixture) or point it at your own `eval/` directory.

Field notes and protocols by a Staff SRE (~20 years in infrastructure/systems, 2+ years running production multi-agent workflows).

## ARE v0.1 Map & Reading List

A deployed agent fails across three coupled layers (`Model · Harness · Environment`):

- **Model**: reasoning, tool selection, instruction adherence, and upstream model drift.
- **Harness**: orchestration loop, context management, state and handoff contracts, permissions, and deterministic rails.
- **Environment**: live APIs, tool schemas, data freshness, IAM reachability, and human-in-the-loop workflows.

ARE organizes day-two reliability work into a four-stage loop (`Define → Build → Verify → Remediate`):

| Stage | Core Question | Essay | Skill |
| :--- | :--- | :--- | :--- |
| **Define** | What defines task completion, safe handoff, blast radius, and cost per successful task? | *Dead Automations* (`400+` scheduled reports, `<3%` adoption — [`queued`](docs/content-backlog.md)) | — |
| **Build** | How do harness boundaries, tool contracts, and change control prevent silent failures? | *Tool & Environment Noise* ([`queued`](docs/content-backlog.md)) | — |
| **Verify** | Does the evaluator match reality without denominator drops, `T0`/`T1` drift, or echo bias? | [*When LLM-as-a-Judge Lies*](site/content/posts/when-llm-as-a-judge-lies/index.md) (`shipped`) | [`eval-reliability-audit`](skills/eval-reliability-audit/SKILL.md) (`shipped`) |
| **Remediate** | How do we attribute failures by layer and replace broken paths instead of patching prompts? | *Fix-by-Replacement* (`24%` repeat failures after stacking `"do not X"` rules & fallbacks — [`queued`](docs/content-backlog.md)) | [`agent-incident-review`](skills/agent-incident-review/SKILL.md) (`shipped`) |

**Reading Map**:
- [ARE v0.1 Framework Overview](site/content/are/index.md) ([中文](site/content/are/index.zh.md)) — five SRE assumptions that break on agents, the three-layer anatomy, and the four-stage loop.
- [Horizontal ARE Literature Canon (2025–2026)](docs/literature-canon.md) — 66-line four-pillar map of primary papers and frontier harness guides, pruned of obsolete early-model baselines.

## Use Today

`skills/` is canonical. Plain `SKILL.md` files — usable with any coding agent that reads skill instructions:

- **[`skills/eval-reliability-audit/SKILL.md`](skills/eval-reliability-audit/SKILL.md)**: Read-only 6-check audit for judge prompts, aggregation scripts, replay configs, and sample eval JSONL (denominator dropping, `T0`/`T1` drift, adoption echo, reach-gap conflation, holistic scoring, replay telemetry isolation).
- **[`skills/agent-incident-review/SKILL.md`](skills/agent-incident-review/SKILL.md)**: Read-only 4-step post-incident attribution protocol (`Model` / `Harness` / `Environment`, `unknown` discipline, `Retire > Fix-by-Replacement > Harness/Tool > Prompt`, mandatory regression eval gate).

```bash
git clone https://github.com/lonelymoon87/agentic-reliability.git && cd agentic-reliability
python3 examples/broken-eval-fixture/aggregate.py
# Point your coding agent at skills/eval-reliability-audit/SKILL.md to audit examples/broken-eval-fixture/ or your own eval/ directory (read-only).
```

### Zero-Key Synthetic Fixture

[`examples/broken-eval-fixture/`](examples/broken-eval-fixture/) holds a 43-line synthetic pipeline ([`sample_10.jsonl`](examples/broken-eval-fixture/sample_10.jsonl), [`aggregate.py`](examples/broken-eval-fixture/aggregate.py), [`judge_prompt.txt`](examples/broken-eval-fixture/judge_prompt.txt)) with intentional defects and no API keys required.

Running `python3 examples/broken-eval-fixture/aggregate.py` reproduces the denominator drop directly:

```text
Reported pass rate (dropped nulls): 7/8 (87.5%)
Full-denominator pass rate:         7/10 (70.0%)
```

Expected `eval-reliability-audit` excerpt against these exact files:

```text
[FAIL] Full Denominator     examples/broken-eval-fixture/aggregate.py:9
       Drops null/timeout rows (sample_10.jsonl:9-10) -> inflates 7/10 (70.0%) to 7/8 (87.5%).
[FAIL] Temporal Alignment   examples/broken-eval-fixture/judge_prompt.txt:11-12
       Grades T0 triage against T1 "resolved" state -> verify time-invariant claims only.
[FAIL] Adoption Echo Split  examples/broken-eval-fixture/aggregate.py:10-13
       Blends 4 reused closures (sample_10.jsonl:1-4) -> report upper/lower bounds (7/10 vs. 3/6).
[FAIL] Reach Gap Split      examples/broken-eval-fixture/judge_prompt.txt:13
       Treats missing log/IAM errors (sample_10.jsonl:8) as reasoning failures -> split reach_gap.
[FAIL] Decomposed Checks    examples/broken-eval-fixture/judge_prompt.txt:14,17
       Single 0.0-1.0 score (>= 0.7 PASS) -> binary checks + deterministic hard rails.
[N/A]  Replay Isolation     (no replay runner config in fixture)
```

**What this audit cannot prove:** Passing all six checks only confirms the pipeline is free of these structural distortions. It does not measure true production accuracy and cannot replace periodic small-sample human calibration against independent ground truth.

## Non-Goals (v0.1)

- **No model training or post-training**: Pretraining, fine-tuning, and RLHF are out of scope.
- **No adversarial security or AI ethics governance**: No jailbreak red-teaming or policy compliance frameworks.
- **No model leaderboards**: No synthetic benchmark horseraces detached from live production harnesses.
- **No monolithic AgentOps platform**: Production notes, audit protocols, and small composable skills only.

## Local Preview, Feedback & License

- **Local site preview** (Hugo generates `/llms.txt` and per-post `.md` twins from `site/content/`):
  `git submodule update --init --depth 1 && hugo server --source site` (`http://localhost:1313`)
- **Feedback**: Seen a production failure mode or eval distortion this misses? Open a [GitHub Issue](https://github.com/lonelymoon87/agentic-reliability/issues) with a desensitized counterexample.
- **License**: Code, templates, fixtures, and `skills/` are MIT ([`LICENSE`](LICENSE)); essays and docs are CC BY 4.0 ([`LICENSE-CONTENT`](LICENSE-CONTENT)).
