# Open-Source Trending Daily Report 2026-08-24

> Generated: 2026-08-24 02:30 (GMT+8)
> Data sources: GitHub Trending page + `gh search repos` (6 AI topics, 7-day window)
> This digest is produced by the agents-radar local automation. All summarization, comparison, and writing are done by the executing agent — no external LLM API is called.

> ⚠️ Data note: the GitHub Trending page did not expose the "stars today" field today (scraped value was `?`), so the board below lists projects and descriptions only; quantitative heat uses the "6 AI topics via `gh search repos`, sorted by stars" results.

---

## 1. GitHub Trending Board (today)

Today's board is dominated by the **"Claude Code / Agent Skills spillover ecosystem"** — at least 7 of the top 20 are directly related:

| Project | Description |
|---------|-------------|
| [Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code) | Use Claude Code, Codex, Pi, OpenCode for free (1.3B+ free tokens) from terminal/app/IDE/phone, voice-supported, ToS-friendly |
| [openai/codex](https://github.com/openai/codex) | OpenAI's lightweight terminal coding agent |
| [MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search) | Local AI job-application framework built on Claude Code |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | A single CLAUDE.md derived from Karpathy's observations on LLM coding pitfalls |
| [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) | Community plugin marketplace for Claude Cowork / Claude Code (read-only mirror) |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) | Self-organizing AI second brain for Obsidian + Claude Code (Karpathy LLM Wiki pattern) |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | 1000+ agent skills from official teams and community, compatible with Claude Code / Codex / Gemini CLI / Cursor |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | "The agent that grows with you" (235k★, among the highest-starred on the board) |
| [apache/maka](https://github.com/apache/maka) | Apache-incubating local-first AI agent workspace; records messages/tool calls/permissions as append-only log |
| [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman) | Personal AI super-intelligence: local-first memory + agent-fleet orchestration + deep research |
| [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) | OpenAI-compatible proxy stacking free tiers of 28 LLM providers behind one /v1 endpoint |
| [makeplane/plane](https://github.com/makeplane/plane) | Open-source Jira / Linear / Monday / ClickUp alternative |
| [PostHog/posthog](https://github.com/PostHog/posthog) | Self-driving product platform: AI observability, analytics, session replay, flags, experiments |
| [basecamp/omarchy](https://github.com/basecamp/omarchy) | Beautiful, Modern & Opinionated Linux |
| [AprilNEA/OpenLogi](https://github.com/AprilNEA/OpenLogi) | Native, local-first Logitech Options+ alternative in Rust |
| [dani-garcia/vaultwarden](https://github.com/dani-garcia/vaultwarden) | Unofficial Bitwarden-compatible server in Rust |
| [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | GPT-Image2 industrial prompt engine & template library (530+ cases) |
| [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | Learn AI engineering from scratch |
| [vorssaint/vorssaint-utils](https://github.com/vorssaint/vorssaint-utils) | Free open-source macOS menu-bar toolkit |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | Your own personal AI assistant. Any OS. Any Platform. The lobster way 🦞 |

---

## 2. Six AI Topic Hotspots (sorted by stars, 7-day window)

**AI Agent frameworks**: [hermes-agent](https://github.com/NousResearch/hermes-agent) (235k) · [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) (75k, 0→1 Claude Code-like harness) · [Agent-Reach](https://github.com/Panniantong/Agent-Reach) (74k, gives agents "eyes" to read the web) · [career-ops](https://github.com/santifer/career-ops) (68k, local AI job search) · [Cherry Studio](https://github.com/CherryHQ/cherry-studio) (50k) · [ppt-master](https://github.com/hugohe3/ppt-master) (48k) · [nanobot](https://github.com/HKUDS/nanobot) (47k) · [CowAgent](https://github.com/zhayujie/CowAgent) (46k) · [ai-agent-book](https://github.com/bojieli/ai-agent-book) (41k) · [CodeWhale](https://github.com/Hmbown/CodeWhale) (40k) · [CopilotKit](https://github.com/CopilotKit/CopilotKit) (37k) · [DeepSeek-Reasonix](https://github.com/esengine/DeepSeek-Reasonix) (35k, DeepSeek-native terminal coding agent)

**LLMs**: [ECC](https://github.com/affaan-m/ECC) (242k, agent harness performance-optimization system) · hermes-agent (235k) · [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) (186k) · [ollama](https://github.com/ollama/ollama) (179k) · [firecrawl](https://github.com/firecrawl/firecrawl) (171k) · [transformers](https://github.com/huggingface/transformers) (164k) · [dify](https://github.com/langgenius/dify) (153k) · [open-webui](https://github.com/open-webui/open-webui) (149k) · [langchain](https://github.com/langchain-ai/langchain) (144k) · [browser-use](https://github.com/browser-use/browser-use) (110k) · [Graphify](https://github.com/Graphify-Labs/graphify) (110k, codebase knowledge graph) · [ponytail](https://github.com/DietrichGebert/ponytail) (109k, "make AI think like the laziest senior dev")

**RAG**: open-webui · langchain · [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) (133k) · Graphify (110k) · [claude-mem](https://github.com/thedotmack/claude-mem) (91k, persistent cross-session context) · [ragflow](https://github.com/infiniflow/ragflow) (89k) · [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) (88k) · [Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) (77k) · [hello-agents](https://github.com/datawhalechina/hello-agents) (74k) · [headroom](https://github.com/headroomlabs-ai/headroom) (67k, token compression) · [anything-llm](https://github.com/Mintplex-Labs/anything-llm) (65k) · [mem0](https://github.com/mem0ai/mem0) (63k) · [llama_index](https://github.com/run-llama/llama_index) (51k)

**Vector databases**: anything-llm · [meilisearch](https://github.com/meilisearch/meilisearch) (59k) · llm-app (58k) · llama_index (51k) · [milvus](https://github.com/milvus-io/milvus) (45k) · [PageIndex](https://github.com/VectifyAI/PageIndex) (35k) · [qdrant](https://github.com/qdrant/qdrant) (34k) · [cognee](https://github.com/topoteretes/cognee) (30k) · [weaviate](https://github.com/weaviate/weaviate) (16k) · [memvid](https://github.com/memvid/memvid) (16k) · [zvec](https://github.com/alibaba/zvec) (15k, Alibaba) · [langchain4j](https://github.com/langchain4j/langchain4j) (12k) · [LEANN](https://github.com/StarTrail-org/LEANN) (12k, MLsys2026 on-device RAG)

**LLM models**: [minimind](https://github.com/jingyaogong/minimind) (54k, train a 64M-param LLM in 2h) · [ScrapeGraphAI](https://github.com/ScrapeGraphAI/Scrapegraph-ai) (29k) · [PocketFlow-Tutorial-Codebase-Knowledge](https://github.com/The-Pocket/PocketFlow-Tutorial-Codebase-Knowledge) (12k) · [PocketFlow](https://github.com/The-Pocket/PocketFlow) (11k) · [KAG](https://github.com/OpenSPG/KAG) (9k) · [rig](https://github.com/0xPlaygrounds/rig) (8k, Rust LLM framework) · [opencompass](https://github.com/open-compass/opencompass) (7k) · [InternLM](https://github.com/InternLM/InternLM) (7k) · [atomic-agents](https://github.com/Eigenwise/atomic-agents) (6k)

**Machine learning**: [tensorflow](https://github.com/tensorflow/tensorflow) (197k) · transformers (164k) · [LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) (103k) · [pytorch](https://github.com/pytorch/pytorch) (102k) · [ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) (89k) · [cs-video-courses](https://github.com/Developer-Y/cs-video-courses) (83k) · [llm-course](https://github.com/mlabonne/llm-course) (81k) · [netdata](https://github.com/netdata/netdata) (80k) · [d2l-zh](https://github.com/d2l-ai/d2l-zh) (79k) · [tesseract](https://github.com/tesseract-ocr/tesseract) (76k) · [scikit-learn](https://github.com/scikit-learn/scikit-learn) (67k)

---

## 3. Trend Interpretation

1. **"Claude Code / Agent Skills" is the open-source traffic engine**: 7 of the top 20 on the trending board, plus learn-claude-code / awesome-agent-skills / claude-mem in the AI Agent Skills topic — all orbit "how to use Claude Code harder, make skills reusable, make memory cross-session." `anthropics/claude-plugins-community` and `VoltAgent/awesome-agent-skills` (1000+) prove **Skills are evolving from personal prompts into distributable infrastructure**; `claude-mem` (91k) and `Graphify` (110k) push "memory / knowledge graph" to the top of the RAG topic.
2. **Local-first / privacy-first is back across the board**: `apache/maka` (local-first agent workspace, append-only log), `openhuman` (local-first memory orchestration), `OpenLogi` (Rust local-first peripheral control), `vaultwarden`, `omarchy` — **"own your stack" moved from slogan to default selling point**, echoing today's HN thread "Apple degrades privacy/encryption of iMessage with AI integrations" (10👍).
3. **Free-tier aggregation proxies are trending**: `free-claude-code` (stacks 1.3B+ free tokens) and `freellmapi` (stacks 28 providers' free tiers behind one /v1) reflect developers' **strong cost-sensitivity and unwillingness to be locked to one vendor** — resonating with CLI-side Qwen Code / OpenCode treating provider breadth as a core feature.
4. **The "laziest senior engineer" philosophy is rising**: `ponytail` (109k, "make AI think like the laziest senior dev — the best code is the code you never wrote") entered the LLM topic head, signaling the community is starting to pay for **"AI should do less, not more"** methodology — in tune with CLI-side Codex #39903 "don't collapse my executed commands" and OpenCode's empty-response attribution, the "less is controllable" ask.
5. **On-device / edge keeps warming**: `LEANN` (MLsys2026, 97% storage savings for on-device RAG), `minimind` (64M-param LLM in 2h), `zvec` (Alibaba's lightweight vector lib) — small models + local inference appear steadily across vector/model topics.
