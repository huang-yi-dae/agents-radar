# Open-Source Trends Daily Report 2026-08-25

> Generated: 2026-08-25 02:30 (GMT+8)
> Data source: GitHub Trending page + `gh search repos` (6 AI topics, 7-day window)
> This report is produced by the agents-radar local automation. All summaries, comparisons, and writing were done by the executing agent — no external LLM API was called.

> ⚠️ Data note: the GitHub Trending page did not expose a "stars today" field today (scraped value was `?`), so the trending table below lists repos and descriptions only; quantitative heat is taken from the 6 AI-topic `gh search repos` results sorted by stars.

---

## 1. GitHub Trending Board (today)

Today's trending board runs three parallel currents — **"Agent Skills / Prompt-as-Code / local-first"** — with projects spilling from both the Claude and Codex ecosystems sharing the stage:

| Project | Description |
|------|------|
| [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | Industrial-grade prompt engine & template library for GPT-Image2 (530+ reverse-engineered cases, 20+ templates, distilled into Skills) |
| [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) | Community plugin marketplace for Claude Cowork / Claude Code (read-only mirror) |
| [MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search) | AI job-application framework that runs on your machine: evaluate listings, tailor resumes, write cover letters, prep interviews |
| [apache/maka](https://github.com/apache/maka) | Apache (Incubating) local-first AI agent workspace; messages, tool calls, and permission decisions recorded as an append-only log |
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | TradingAgents: multi-agent LLM financial trading framework |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) | Self-organizing AI second brain for Obsidian + Claude Code (Karpathy LLM Wiki pattern) |
| [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | Learn AI engineering from scratch: Learn it. Build it. Ship it. |
| [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman) | Your personal AI super-intelligence: local-first memory + agent-fleet orchestration + deep research |
| [basecamp/omarchy](https://github.com/basecamp/omarchy) | Beautiful, modern, opinionated Linux distribution |
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 100+ AI Agents, Agent Skills and RAG apps — free and open source |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | A single CLAUDE.md distilled from Karpathy's observations on LLM coding pitfalls |
| [openai/codex](https://github.com/openai/codex) | OpenAI's lightweight coding agent that runs in your terminal |
| [marin-community/marin](https://github.com/marin-community/marin) | Open-source framework for foundation-model research and development |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Makes your AI agent think like the laziest senior dev in the room — "the best code is the code you didn't write" |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Official, Anthropic-managed directory of high-quality Claude Code plugins |
| [asciimoo/hister](https://github.com/asciimoo/hister) | Your own search engine |

---

## 2. Six AI-Topic Hotspots (sorted by stars, 7-day window)

**AI Agent frameworks**: [hermes-agent](https://github.com/NousResearch/hermes-agent) (236k) · [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) (75k, a from-scratch Claude Code-like harness) · [Agent-Reach](https://github.com/Panniantong/Agent-Reach) (75k, gives your agent eyes to read the whole internet) · [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) (73k) · [career-ops](https://github.com/santifer/career-ops) (68k, local AI job search)

**LLMs**: [ECC](https://github.com/affaan-m/ECC) (243k, agent-harness performance optimization system) · hermes-agent (236k) · [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) (186k) · [ollama](https://github.com/ollama/ollama) (179k, now bundles Kimi-K2.6 / GLM-5.2 / MiniMax / DeepSeek / gpt-oss) · [firecrawl](https://github.com/firecrawl/firecrawl) (172k)

**RAG**: [open-webui](https://github.com/open-webui/open-webui) (149k) · [langchain](https://github.com/langchain-ai/langchain) (144k) · [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) (134k) · [graphify](https://github.com/Graphify-Labs/graphify) (110k, codebase knowledge graph) · [claude-mem](https://github.com/thedotmack/claude-mem) (91k, cross-session persistent context)

**Vector databases**: [anything-llm](https://github.com/Mintplex-Labs/anything-llm) (65k) · [meilisearch](https://github.com/meilisearch/meilisearch) (59k) · [llm-app](https://github.com/pathwaycom/llm-app) (58k) · [llama_index](https://github.com/run-llama/llama_index) (51k) · [milvus](https://github.com/milvus-io/milvus) (45k)

**LLM models**: [minimind](https://github.com/jingyaogong/minimind) (54k, train a 64M-param LLM from scratch in 2h) · [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) (29k) · [PocketFlow-Tutorial-Codebase-Knowledge](https://github.com/The-Pocket/PocketFlow-Tutorial-Codebase-Knowledge) (12k) · [PocketFlow](https://github.com/The-Pocket/PocketFlow) (11k) · [KAG](https://github.com/OpenSPG/KAG) (9k)

**Machine learning**: [tensorflow](https://github.com/tensorflow/tensorflow) (197k) · [prompts.chat](https://github.com/f/prompts.chat) (167k) · [transformers](https://github.com/huggingface/transformers) (164k) · [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) (103k) · [pytorch](https://github.com/pytorch/pytorch) (102k)

---

## 3. Trend Interpretation

1. **"Prompt-as-Code / Skills as infrastructure" keeps rising**: the trending board mixes `awesome-gpt-image-2` (reverse-engineered prompts distilled into Skills), `andrej-karpathy-skills` (a CLAUDE.md distilled from coding pitfalls), and `claude-plugins-official/community`; combined with `learn-claude-code`, `awesome-llm-apps`, and `claude-mem` in the Agent topic — **"prompts/skills" are evolving from personal know-how into distributable, reusable engineering assets**.

2. **Local-first / privacy-first is back across the board**: `apache/maka` (local-first agent workspace, append-only log), `openhuman` (local-first memory orchestration), `omarchy`, `hister` (your own search engine) — **"own your stack" has gone from slogan to default selling point**, echoing today's HN wave of "AI backlash / privacy erosion" sentiment.

3. **Multi-model local aggregation is now a default selling point**: ollama's description now reads "Get up and running with Kimi-K2.6, GLM-5.2, MiniMax, DeepSeek, gpt-oss" — **stacking multiple models behind one local command** is replacing "single official model", in sync with the CLI-side Qwen Code / OpenCode treating provider breadth as a core feature.

4. **The "laziest senior engineer" philosophy is ascending**: `ponytail` ("make your AI think like the laziest senior dev; the best code is the code you didn't write") reached the top of the LLM topic, signaling the community is buying into the **"AI should do less, not more"** methodology — in sync with CLI-side Codex "don't collapse my executed commands" and OpenCode's "less is controllable" asks.

5. **Vertical agent apps are landing**: `TradingAgents` (multi-agent financial trading) and `ai-job-search` / `career-ops` (AI job search) reached the trending board and the Agent topic head — **agents are moving from "general harness" toward "specific workflow replacement"**, echoing today's HN "Coding expertise is going to collapse from AI reliance" (524👍/517💬) career-anxiety narrative.
