# Positioning, About Copy & Monorepo SSOT Spec (`agentic-reliability.com`)

## 1. Site Identity & Homepage Positioning
- **Domain**: `agentic-reliability.com`
- **Aesthetic Benchmark**: `lilianweng.github.io`, `lethain.com` — calm, minimalist, zero marketing hype, zero preachy manifestos.
- **Stack**: Hugo + PaperMod (single Go binary, zero npm/JS build chain) deployed on Cloudflare Pages from the single public GitHub repository (`agentic-reliability`).
- **Distribution Strategy**: `agentic-reliability.com` is the canonical reading surface; distribute selectively to high-signal communities (Hacker News, LinkedIn, X, Reddit engineering subs, plus Chinese engineering channels where appropriate).

### Homepage 3-Sentence Positioning (`homeInfoParams` / Hero Copy)

- **English (Canonical)**:
  > **Reliability of agents, not by agents.** Even when every underlying service returns `200 OK`, production AI agents across coding, support, data, and business workflows fail silently across `Model · Harness · Environment` — making Agent Reliability Engineering (ARE) the upstream extension of SRE to delegated task outcomes. This site shares empirical production notes, failure postmortems, clean Markdown endpoints (`/llms.txt` and `.md` twins), and portable `SKILL.md` protocols, starting with honest measurement before control.

- **中文版（`/zh/` 首页导语）**：
  > **用 Agent 值班，和给 Agent 值班，不是一件事（`Reliability of agents, not by agents`）。** 当 AI Agent 进入编码、客服、数据分析与业务流关键路径，即便底层服务全部 `200 OK`，被委托的任务依然可能在 `Model · Harness · Environment` 耦合链路里静默失真；ARE 正是 SRE 向任务结果层的延伸。这里记录一线生产实证笔记、故障复盘、面向 Agent 的纯净 Markdown（`/llms.txt` 与 `.md` 原文）及可复用 `SKILL.md`，从「测量先于控制」开始。

### Page Role Split (`/` vs. `/are/` vs. `/about/`)
- **`/` & `/posts/` (Chronological Evidence Stream)**: Leads directly with empirical production essays (Post #01: *When LLM-as-a-Judge Lies*). Never lead the blog stream with an unvalidated manifesto.
- **`/are/` (*Start Here — ARE Framework*)**: Evergreen, versioned reference map (`v0.1` → `v0.2`...) covering the 5 broken SRE assumptions, `Model · Harness · Environment` system anatomy, the `Define → Build → Verify → Remediate` loop, live post/skill status matrix, Non-Goals, and changelog. Updated in place as new posts and skills ship (published SSOT: [`site/content/are/index.md`](../site/content/are/index.md) / [`index.zh.md`](../site/content/are/index.zh.md)).
- **`/about/`**: Concise 3-paragraph mission and background statement (v4 copy below) with a one-line pointer to `/are/` for the technical framework map.

---

## 2. About Page Copy (Bilingual, Approved v4)

### English (Canonical)

> **About Agentic Reliability**
>
> As AI agents write code, review changes, triage tickets, run analyses, and execute cross-system workflows, they stop being side demos and become core production dependencies and change producers.
>
> **Agent Reliability Engineering (ARE)** focuses on the engineering work that starts after day one in production: measuring non-deterministic systems honestly, building iteration loops that do not regress, designing external control planes and error budgets for autonomous actions, and translating two decades of software and site reliability practices to multi-agent systems.
>
> This site collects engineering notes, production case studies, evaluation frameworks, and accompanying skills or small tools drawn from real-world deployments. Everything here is built for both human readers and AI agents—served as clean Markdown alongside the web pages, with reusable skills or tooling attached where they genuinely help. *(On the live site, append a one-line pointer to `/are/`.)*

### 中文版

> **关于 Agentic Reliability**
>
> 当 AI Agent 开始在企业里写代码、审变更、回工单、做分析、执行跨系统操作时，它们就不再是聊天玩具，而是生产系统里真正的核心依赖和变更来源。
>
> **Agent Reliability Engineering（ARE / Agent 可靠性工程）** 关注的是“跑通 Demo 之后”的硬核工程问题：如何科学评估非确定性系统的真实效果、如何设计防退化的迭代闭环、如何为自主行为建立外部控制面与错误预算，以及如何把软件工程与 SRE 沉淀了二十年的可靠性方法论，真正落地到多 Agent 生产系统里。
>
> 这里记录的是来自一线大规模生产实践的工程笔记、实证案例、评估框架，以及相关的 Skill 与小工具。所有内容同时面向人类读者与 AI Agent 设计——提供纯净的 Markdown 原文，并在合适时附带可复用的 Skill 或工具集。*（站点上线时末尾附一行指向 `/zh/are/` 顶层框架地图的入口。）*

---

## 3. Monorepo Architecture, Agent-Native Publishing & SSOT Spec

Website (`agentic-reliability.com`) and public GitHub repository (`agentic-reliability`) live in a **single Monorepo** so empirical essay revisions and companion `SKILL.md` updates ship atomically in one commit.

### Single Source of Truth (SSOT) Rules (Zero Copy Drift)
1. **Published Prose SSOT (`site/content/`)**: Once an essay or evergreen page (`/are/`, `/about/`) ships, `site/content/` (`index.md` for canonical EN at `/`, `index.zh.md` for ZH at `/zh/`) is the sole source of truth. Retire working `draft-*.md` files from `docs/posts/<nn>-<slug>/` upon publication (retaining only `blueprint.md` and `research-references.md`). Keep root `README.md` as a compact (~80–100 line) English routing map rather than duplicating `/are/`.
2. **Build-Time `/llms.txt` & Clean `.md` Twins**: Configure Hugo `Custom Output Formats` in `site/hugo.toml` so Cloudflare Pages builds (`hugo --source site --gc --minify`) automatically emit `/llms.txt` and per-page `index.md` twins with clean frontmatter and raw Markdown body. Never check generated `public/`, `resources/`, or hand-copied `.md` twins into git.
3. **Physical Single-Source `skills/`**: Every cross-agent companion skill (<150 lines, compatible with Claude Code, Codex, Antigravity, and Cursor) lives exclusively at repo root `skills/<name>/SKILL.md` (with any template embedded inline rather than scattered into a separate top-level `templates/` folder). Website posts and `/llms.txt` reference the canonical `skills/<name>/SKILL.md` path directly (or via Hugo `module.mounts` if static serving is needed later).
4. **Dual Entry-Point Flow**:
   - **Website (`Read & Fetch` plane)**: Human engineers read bilingual essays and `/are/`; research/coding agents fetch `/llms.txt` → per-post `.md` endpoints without HTML noise, then follow each post's *Companion Skill* footer link to GitHub.
   - **GitHub Repo (`Action & Install` plane)**: Engineers and local coding agents scan the English `README.md`, install `skills/<name>/SKILL.md` directly into their harness, open issues/PRs, and follow links back to the empirical essays backing each check.
5. **Pre-Publish Desensitization Gate**: Before pushing to the public remote or promoting drafts from `docs/` into `site/content/`, verify zero company/product/team names, internal URLs, ticket keys, unredacted logs, or internal session notes remain in tracked files (move private scratch handoffs to the unversioned private workspace before public release).
