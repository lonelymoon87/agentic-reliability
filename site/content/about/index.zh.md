---
title: "关于 Agentic Reliability"
description: "Agent Reliability Engineering（ARE / Agent 可靠性工程）：面向生产多 Agent 系统的科学评估、防退化迭代闭环与外部控制面实践。"
draft: false
ShowToc: false
ShowReadingTime: false
ShowBreadCrumbs: true
---

当 AI Agent 开始在企业里写代码、审变更、回工单、做分析、执行跨系统操作时，它们就不再是聊天玩具，而是生产系统里真正的核心依赖和变更来源。

**Agent Reliability Engineering（ARE / Agent 可靠性工程）** 关注的是“跑通 Demo 之后”的硬核工程问题：如何科学评估非确定性系统的真实效果、如何设计防退化的迭代闭环、如何为自主行为建立外部控制面与错误预算，以及如何把软件工程与 SRE 沉淀了二十年的可靠性方法论，真正落地到多 Agent 生产系统里。

这里记录的是来自一线大规模生产实践的工程笔记、实证案例、评估框架，以及相关的 Skill 与小工具。所有内容同时面向人类读者与 AI Agent 设计——提供纯净的 Markdown 原文，并在合适时附带可复用的 Skill 或工具集。

本站由一名 Staff SRE 维护（约 20 年基础设施与系统经验，2 年以上生产 multi-agent 工作流运行经验）。

快速入口：[ARE v0.1 框架地图](../are/index.zh.md) · [GitHub 仓库与配套 Skill](https://github.com/lonelymoon87/agentic-reliability) · 部署站点提供面向 Agent 的纯净索引 `/llms.txt`（中文 `/zh/llms.txt`）。
