# 开源趋势日报 2026-08-26

> 生成时间: 2026-08-26 02:30 (GMT+8)
> 数据来源: GitHub Trending 页面 + `gh search repos` 6 个 AI 主题（7 天窗口，自 2026-08-19 起），未调用任何 LLM
> 本日报由 agents-radar 本地自动化生成，所有摘要/撰写均由执行代理人工完成，未调用任何外部大模型 API。

---

## 今日开源趋势概览

# 开源趋势日报（2026-08-26）

## 1. GitHub Trending（每日榜）

> 注：trending 页面当日未暴露「当日 star 增量」字段，下列项目仅按上榜顺序列出，不杜撰数字。

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) — Anthropic 官方维护的 Claude Code 插件目录（高质插件官方清单）。
- [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) — Claude Cowork / Claude Code 的社区插件市场。
- [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) — 面向 Obsidian + Claude Code 的自组织 AI 第二大脑。
- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) — 从 Karpathy 方法论提炼的单文件 CLAUDE.md，改善 Claude Code 行为。
- [apache/maka](https://github.com/apache/maka) — Apache (Incubating) 的本地优先（local-first）AI agent 工作区。
- [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman) — 本地优先的个人 AI 超级智能「大脑」。
- [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) — GPT-Image2 工业级提示词引擎与模板库（530+ 案例逆向）。
- [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) — 多智能体 LLM 金融交易框架。
- [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) — 100+ 开源 AI Agent / Agent Skills / RAG 应用。
- [basecamp/omarchy](https://github.com/basecamp/omarchy) — Basecamp 出品、现代且强主张的 Linux 发行。
- [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) — 从零学、做、交付 AI 工程。
- [marin-community/marin](https://github.com/marin-community/marin) — 基础模型研发的开源框架。
- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) — 让 AI agent 像「最懒的高级工程师」一样思考。
- [openai/codex](https://github.com/openai/codex) — OpenAI 轻量终端编码 agent（长期占据 trending）。
- [asciimoo/hister](https://github.com/asciimoo/hister) — 自建搜索引擎。

## 2. 主题检索信号（7 天窗口，按 star 排序）

| 主题 | 代表仓库（star） | 信号 |
|------|----------------|------|
| AI Agent 框架 | hermes-agent (236k)、learn-claude-code (75k)、Agent-Reach (75k)、career-ops (68k) | agent harness + Claude Code 学习资料热度高 |
| 大模型（LLM） | ECC (243k)、hermes-agent (236k)、AutoGPT (186k)、ollama (179k)、firecrawl (172k) | agent harness 性能优化 + 自托管推理（ollama 支持 Kimi-K2.6/GLM-5.2 等） |
| RAG 检索增强 | open-webui (149k)、langchain (144k)、awesome-llm-apps (134k)、claude-mem (91k) | 持久化上下文（claude-mem）进入主流视野 |
| 向量数据库 | anything-llm (65k)、meilisearch (59k)、llm-app (58k)、llama_index (51k)、milvus (45k) | 混合检索 / 企业 RAG 管道模板 |
| LLM 模型 | minimind (55k)、ScrapeGraphAI (29k)、PocketFlow (11k) | 从零训小模型 + 100 行 LLM 框架 |
| 机器学习 | tensorflow (197k)、prompts.chat (167k)、transformers (164k)、LLMs-from-scratch (103k)、pytorch (102k) | 经典 ML 框架长青 |

## 3. 关键观察

1. **Claude Code 插件生态今天集中爆发**：官方目录 `claude-plugins-official` + 社区市场 `claude-plugins-community` 同时登上 trending，叠加 `claude-obsidian`、`andrej-karpathy-skills`、`learn-claude-code`，Claude Code 的「插件 / 技能 / 第二大脑」周边工具链是今日最清晰的热点。Anthropic 正把 Claude Code 从「单一 CLI」扩成「可扩展平台」。
2. **local-first AI workspace 成批上榜**：apache/maka、openhuman、omarchy 指向「本地优先、隐私优先」的 AI 工作区趋势，与 OpenClaw 生态的「家庭边缘网格」方向相互印证。
3. **agent harness 性能优化是暗线**：ECC（agent harness 性能优化系统，243k）、hermes-agent（236k）在 LLM 与 Agent 双榜登顶，说明社区焦点从「能跑」转向「跑得快、跑得省」。
