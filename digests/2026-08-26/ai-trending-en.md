# Open-Source Trending Daily Report 2026-08-26

> Generated: 2026-08-26 02:30 (GMT+8) | Sources: GitHub Trending page + `gh search repos` across 6 AI topics (7-day window)
> Data source: raw scrape, no LLM used. This report is produced by the agents-radar local automation; all writing was done by the executing agent.

---

## 1. GitHub Trending Today (top 15)

> Note: the GitHub Trending page did not expose a "stars today" field, so the table lists repos and descriptions only — it does not represent daily star increments.

| # | Repo | Description |
|---|------|-------------|
| 1 | [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | Prompt as Code: industrial-grade GPT-Image2 prompt engine & template library (530+ reverse-engineered cases) |
| 2 | [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) | Community plugin marketplace for Claude Cowork / Claude Code |
| 3 | [apache/maka](https://github.com/apache/maka) | Apache Maka (Incubating): a local-first AI agent workspace |
| 4 | [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | Multi-agent LLM financial trading framework |
| 5 | [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) | Self-organizing AI second brain for Obsidian + Claude Code |
| 6 | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | Learn it. Build it. Ship it: AI engineering from zero |
| 7 | [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman) | Your personal AI super-intelligence: a local-first brain that builds its own knowledge |
| 8 | [basecamp/omarchy](https://github.com/basecamp/omarchy) | Beautiful, Modern & Opinionated Linux configuration |
| 9 | [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 100+ open-source AI Agents / Agent Skills / RAG apps |
| 10 | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | A single CLAUDE.md to improve Claude Code behavior, derived from Karpathy's style |
| 11 | [openai/codex](https://github.com/openai/codex) | Lightweight coding agent that runs in your terminal |
| 12 | [marin-community/marin](https://github.com/marin-community/marin) | Open-source framework for foundation-model R&D |
| 13 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Makes your AI agent think like the laziest senior dev in the room |
| 14 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Official, Anthropic-managed directory of Claude Code plugins |
| 15 | [asciimoo/hister](https://github.com/asciimoo/hister) | Your own search engine |

**Trend read**: today's board is dominated by the "Claude Code spillover ecosystem" — a community plugin marketplace (#2), the official plugin directory (#14), a Karpathy-style CLAUDE.md skill (#10), and an Obsidian second brain (#5) all extend Claude Code; the rest are "local-first agent workspaces" (apache/maka, openhuman) and vertical frameworks (TradingAgents for finance, ponytail for engineered thinking). Prompt engineering (awesome-gpt-image-2) and "learn AI engineering from scratch" still hold steady traffic.

## 2. Hot AI-Topic Repos (updated in last 7 days, sorted by stars)

| Topic | Representative repos (stars) |
|-------|------------------------------|
| AI Agent frameworks | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) (236k), [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) (75k), [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) (75k) |
| LLM (large models) | [affaan-m/ECC](https://github.com/affaan-m/ECC) (243k), [ollama/ollama](https://github.com/ollama/ollama) (179k), [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) (172k) |
| RAG | [open-webui/open-webui](https://github.com/open-webui/open-webui) (150k), [langchain-ai/langchain](https://github.com/langchain-ai/langchain) (145k), [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) (92k) |
| Vector databases | [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) (65k), [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) (59k), [run-llama/llama_index](https://github.com/run-llama/llama_index) (52k), [milvus-io/milvus](https://github.com/milvus-io/milvus) (46k) |
| LLM models | [jingyaogong/minimind](https://github.com/jingyaogong/minimind) (55k, train a 64M-param LLM from scratch in 2h), [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) (30k), [PocketFlow](https://github.com/The-Pocket/PocketFlow) (11k) |
| Machine learning | [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) (198k), [f/prompts.chat](https://github.com/f/prompts.chat) (168k), [huggingface/transformers](https://github.com/huggingface/transformers) (164k), [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) (104k), [pytorch/pytorch](https://github.com/pytorch/pytorch) (103k) |

> Reading note: results above match the topic, have a push in the last 7 days, and are sorted by stars — they reflect **sustained-interest AI-topic repos, not daily new stars**. Note `claude-mem` (persistent context) and `minimind` (train a small model from scratch) entering the high-star zone, echoing the "session persistence" push across CLI/Claw repos.

## 3. Cross-cutting Summary

- **Claude Code spillover is the single biggest trend gravity**: plugin marketplaces (community + official), skill libraries, second brains, and CLAUDE.md derivatives all hit the board at once — the ecosystem is moving from "a tool" to "composable workflow assets".
- **Local-first is back**: apache/maka, openhuman, and claude-obsidian all lead with local/privacy-first positioning, echoing the "trusted sandbox execution"议题 on the CLI side at the product level.
- **"Memory / persistence" is a cross-layer consensus**: from claude-mem on Trending to high-star RAG repos to session-persistence PRs in every CLI/Claw — the whole stack is pouring the "controllable state" foundation.
