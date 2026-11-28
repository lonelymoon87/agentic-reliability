---
title: "Agent Reliability Engineering (ARE) v0.1"
description: "Reliability of agents, not by agents —— 面向生产 AI Agent 的水平可靠性工程框架：5 条失效的传统 SRE 假设、Model · Harness · Environment 三元模型与 Define → Build → Verify → Remediate 四步闭环。"
draft: false
ShowToc: true
TocOpen: false
ShowReadingTime: true
ShowBreadCrumbs: true
---

> **核心边界**：`Reliability of agents, not by agents` —— 用 Agent 值班，和给 Agent 值班，不是一件事。

过去两年，一线值班有个明显变化：传统基础设施引发的常规 SRE 工单在变少，生产环境 AI Agent 引发的异常、误导和排障工单却在变多。值班只是我看到它的窗口，问题本身横跨编码、客服、数据分析和跨系统业务流：Agent 已经进入生产关键路径，成了真实的核心依赖与变更来源。

过去我们问的是「服务有没有正常工作」；现在即便所有底层服务都返回 `200 OK`、指标全绿，还是得追问一句：**被委托的那件事，到底办成没有？** Agent 正在成为站点可靠性的新上游，ARE 则是 SRE 向任务结果层的延伸。

---

## 一、五条在 Agent 上失效的传统 SRE 假设

把成熟的 SRE 手段直接搬给 Agent 时，五条默认前提会同时失效：

1. **故障可复现**：受采样随机性与外部实时状态影响，同输入重跑一次，工具轨迹和结论可能完全变样。
2. **二值健康检查**：进程存活与 `200 OK` 不再够用；Agent 最棘手的是静默失真（`Fail-Plausible`），接口正常、排版工整，内容却在礼貌编造依据或漏查关键数据源。
3. **回滚即止血**：即使本仓一行代码没动，上游模型快照漂移、知识库更新或下游工具 Schema 调整照样会让质量陡降，回滚自己的仓库止不住血。
4. **靠 Stack Trace 定位**：没有崩溃行号，坏结果往往埋在十几轮前的一次工具空返回或上下文污染里，到总结轮才爆发。
5. **确定性测试 Oracle**：开放式任务没有唯一标准字符串，连守门的自动化裁判（`LLM-as-a-Judge`）自身都有系统性偏差。

---

## 二、三元系统模型与四步闭环

线上故障很少只出在模型权重上。生产 Agent 是 **`Model · Harness · Environment`** 三元耦合系统：**`Model`** 决定推理上限、指令遵循与单次调用成本；**`Harness`** 负责提示词编排、工具契约（`ACI`）、上下文治理、状态流转与确定性护栏；**`Environment`** 则是外部 API、权限边界、实时数据状态与并发变更源。

围绕这三层，ARE v0.1 按四步闭环运转：

- **Define（定义契约与预算）**：先钉死「什么叫办成了」。除了准确率，还要核算 `cost per successful task`，把重试、废轮次 Token 与人工返工全算进分母；同时摸清任务跑多长、多少轮之后开始退化（`horizon / endurance`）。对长程任务，强制约定四类交接终态：`completed`（按契约完成）、`safe_handoff`（触及能力或权限边界，附干净证据交回人类）、`failed`（触发硬错误或熔断终止）、`outcome_unknown`（外部状态未确认，严禁伪装成已解决）。
- **Build（划确定性边界）**：只读探查给足上下文，带外部副作用的写操作由确定性代码、IAM 隔离或人工审批卡死硬边界；工具返回显式区分执行报错、查无数据与权限受限（`reach_gap`），防止模型对着残缺回执硬猜。模型切换、Prompt 改动与工具契约升级一律纳入变更管理与模型漂移（Model Drift）监控。
- **Verify（诚实测量与校准）**：全量进线任务统一分母，拆开外部触达缺口（`reach_gap`）与自身缺陷（`agent_defect`）；离线回放跑在隔离快照与独立命名空间，关键路径考核多轮一致性（`pass^k`），并用定期小样本人工盲审校准自动裁判。
- **Remediate（止血、替换与回归门禁）**：事故处置严格遵循 `退役止损（砍掉死自动化或收紧越界权限） > 替换故障路径（Fix-by-Replacement，直接重写坏链路） > 修工具与 Harness > 最后才补 Prompt`，杜绝堆砌 `"do not X"` 补丁和多层兜底。每次复盘必须新增至少一条回归 Eval Case 合入 `Verify`，没有回归门禁不算结案。

---

## 三、为什么第一篇实战从 Eval 开始（测量先于控制）

先有尺子，才谈得上控制。

尺子一旦失真，后面的架构重构、模型升级和成本优化全是在盲飞。我们自己踩过：线上自动看板稳稳报出 `93%` 有用率，拉出真实结案工单剥离 `T0/T1` 时间错位和 `49%` 人类顺手沿用的回声后，真实有效率其实只落在 `42%–73%` 之间。先把测量仪表校准，控制面和持续迭代才立得住，这也是本站[首发文章](../posts/when-llm-as-a-judge-lies/index.zh.md)从 `LLM-as-a-Judge` 切入的原因。

---

## 四、v0.1 进展状态表

| 闭环阶段 | 核心工程问题 | 文章与配套资产 | 状态 |
| :--- | :--- | :--- | :--- |
| **Define** | 成功契约、`cost per successful task`、`horizon / endurance`、四态交接语义 | 价值轴与长程边界实证笔记 | `open question` |
| **Build** | 确定性 Harness、工具契约降噪、变更管理与模型漂移 | 环境与工具噪音 / 模型漂移实证笔记 | `open question` |
| **Verify** | 全分母核算、`T0/T1` 对齐、回声剥离、小样本校准 | [《当 LLM-as-a-Judge 开始说谎》](../posts/when-llm-as-a-judge-lies/index.zh.md)（EN & ZH） | `shipped` |
| **Verify** | 生产评估流水线 6 项只读审计协议 | [`skills/eval-reliability-audit`](https://github.com/lonelymoon87/agentic-reliability/blob/main/skills/eval-reliability-audit/SKILL.md) | `shipped` |
| **Remediate** | 三元归因、修复优先级与强制回归门禁 | [`skills/agent-incident-review`](https://github.com/lonelymoon87/agentic-reliability/blob/main/skills/agent-incident-review/SKILL.md) | `shipped` |
| **Remediate** | 用 `Fix-by-Replacement` 替代脆弱兜底与提示词补丁 | [Post #02《别再给 Agent 打补丁了》](https://github.com/lonelymoon87/agentic-reliability/blob/main/docs/content-backlog.md) | `queued` |

*状态词表：`shipped`（已上线或仓库内就绪可用）、`drafting`（已有成稿或正在改稿）、`queued`（已排入近期写作队列）、`open question`（待专题展开）。*

---

## 五、v0.1 不做什么（Non-Goals）

- **不做模型预训练、微调或强化学习（Pretraining / SFT / RL）**：把基础模型视作带随机性与上游漂移的外部生产依赖，专注系统层工程治理。
- **不做对抗安全红队与宏观 AI 伦理治理**：聚焦真实业务委托下的执行稳定性、失败归因与副作用控制。
- **不做通用模型排行榜**：脱离具体 `Harness`、权限环境与成本分母的公开跑分，无法直接指导线上选型。
- **不造大一统的重型 AgentOps 平台**：只输出经受过生产验证的工程方法与跨 Agent 即插即用的轻量 `SKILL.md`。

---

## Changelog

- **v0.1 (2026-11)**：确立 `Reliability of agents, not by agents` 核心边界、5 条失效的传统 SRE 假设、`Model · Harness · Environment` 三元系统模型与 `Define → Build → Verify → Remediate` 四步闭环；同步发布首篇实战文章[《当 LLM-as-a-Judge 开始说谎》](../posts/when-llm-as-a-judge-lies/index.zh.md)，以及 `eval-reliability-audit` 与 `agent-incident-review` 两个配套 Skill。

---

关于本站与写作背景见[关于页面](../about/index.zh.md)；仓库源码与全部配套 Skill 位于 [GitHub](https://github.com/lonelymoon87/agentic-reliability)。
