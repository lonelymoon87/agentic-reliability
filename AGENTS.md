# Agentic Reliability (`agentic-reliability.com`)

## 1. Positioning
- **Site**: `agentic-reliability.com` (Cloudflare Pages, minimal Hugo + PaperMod aesthetic in the spirit of `lilianweng.github.io` and `lethain.com`).
- **Topic**: **Agent Reliability Engineering (ARE)** — a **horizontal, domain-agnostic engineering discipline** treating production AI agents across coding, customer support, data analysis, SaaS/business workflows, and operations as real production dependencies and change producers (availability, deterministic/stochastic harness stability, context physics, trajectory observability, and end-to-end evaluation closed-loops). **ARE ≠ vertical `AIOps / AI-for-SRE`**; incident triage is merely one empirical workload case study, never the boundary of the site.
- **Agent-Native Publishing**: Minimal HTML for humans, clean raw Markdown (`/llms.txt` and per-post `.md` endpoints) for agents, plus lightweight cross-agent Skills (`SKILL.md`) or small tools when genuinely useful.

## 2. How We Work Together
The author is a Staff SRE with ~20 years of infrastructure/systems experience and 2+ years running production multi-agent systems.

Keep collaboration light and natural rather than template-driven:
- **Talk like a peer, not a report generator**: Be direct and conversational. It is completely fine to weave in side thoughts, pacing nudges, or candid pushback naturally—no need to force rigid sections or formal checklists into every reply.
- **Draft first, review fast**: Put concrete drafts or options on the table so the author can react and steer as editor, rather than starting from a blank page.
- **Chinese review → bilingual ship**: Iterate in natural Chinese first (keep idiomatic English engineering terms like `multi-agent`, `LLM-as-a-Judge`, `on-call`, `reach gap` untranslated; avoid stiff translationese, lecturing, or defensive hedging). Once approved, produce both the canonical English edition and the final Chinese edition.
- **Bias toward shipping real posts**: Let the broader ARE framework grow bottom-up from published production essays rather than spending upfront cycles on big manifestos or CSS/theme tweaks. Once real pain points are validated, open-source tools/skills and automated pipelines are very welcome.

## 3. Desensitization & Integrity Red Lines
Never commit or publish:
- Company names, internal product names, team acronyms, internal hostnames/URLs, Jira/ticket keys, or employee names.
- Credentials, tokens, API keys, or raw unredacted production logs.
- **Data calibration**: Scale figures may be cleanly rounded for readability and anonymity (e.g., `~150 alerts/week`, `1,000+ resolved incidents`), while empirical ratios (`93% / 73% / 42%`, `24%`, `78% agreement`) must stay truthful—never invent unsupported numbers or metrics.

## 4. Repo Layout
```text
agentic-reliability/
├── README.md                         # Concise EN entry map, ARE v0.1 table & skill index
├── AGENTS.md                         # Project context & light collaboration guide
├── LICENSE                           # Dual-domain license index + MIT text (code, templates & skills/)
├── LICENSE-CONTENT                   # CC BY 4.0 license for site/content/ and docs/
├── .github/
│   └── workflows/
│       └── verify.yml                # Minimal CI gate (Hugo build, feeds, skills, fixture & links)
├── docs/                             # Drafting workbench (retire draft-*.md once moved to site/)
│   ├── positioning-and-about.md      # Site positioning, About copy (EN/ZH), Monorepo SSOT spec
│   ├── content-backlog.md            # Production ARE post queue
│   ├── literature-canon.md           # Global 4-pillar horizontal ARE literature & benchmark map
│   └── posts/
│       └── 01-when-llm-as-a-judge-lies/
│           ├── blueprint.md
│           └── research-references.md
├── examples/                         # Minimal zero-key synthetic fixtures for companion skills
│   └── broken-eval-fixture/
│       ├── sample_10.jsonl
│       ├── aggregate.py
│       └── judge_prompt.txt
├── site/                             # Minimal Hugo + PaperMod site for Cloudflare Pages (published SSOT)
└── skills/                           # Canonical cross-agent SKILL.md companions (<150 lines each)
    ├── eval-reliability-audit/
    │   └── SKILL.md
    └── agent-incident-review/
        └── SKILL.md
```

## 5. Global Reference & Audit Guidance
- When drafting new posts, designing companion `SKILL.md` workflows, or reviewing external or internal AI agent architectures against ARE principles, consult `docs/literature-canon.md` (and any optional private research workspace mounted alongside this repository, if available) before running ad-hoc searches.
