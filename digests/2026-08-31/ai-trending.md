# 开源 AI 趋势日报（2026-08-31）

> 生成时间：2026-08-31 02:30 CST ｜ 数据窗口：GitHub Trending 当日榜 + 6 个 AI 主题近 7 天（pushed:>2026-08-24）
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> 说明：GitHub Trending 页面当日未暴露「当日 star 增量」字段（仅显示累计 star），下方列出项目名与简介；6 个主题用 `gh search repos` 按 star 排序取近 7 天活跃仓库。

## 今日总览

Trending 榜呈现「**Agent Skills 库 + 轻量 LLM 训练/推理 + 安全/逆向**」三股潮流：**archify**（可验证架构图 Agent Skill）、**scientific-agent-skills**（把任意 agent 变成 AI Scientist）、**minimind**（2 小时训 64M LLM）、**reverse-skill**（授权渗透测试）、**patent-disclosure-skill**（中国专利 Skill）直接呼应大鹅「可复用进 Next.js/全栈实战」与「Agent 知识管理」兴趣。6 个主题榜里，**ollama 已支持 Kimi-K2.6 / GLM-5.2 / MiniMax / DeepSeek / gpt-oss 多模型**成为 LLM 主题焦点；**thedotmack/claude-mem（跨会话持久上下文）** 在 RAG 榜冒头，与 OpenClaw/CoPaw 的长期记忆线互为印证；**hermes-agent（⭐238k）、ECC（⭐244k）** 领跑 Agent 与 LLM 主题。

## GitHub Trending 当日榜（Top 16）

| 项目 | 简介（清洗自 Trending 页） |
|------|--------------------------|
| THU-MAIC/OpenMAIC | 开放多智能体互动课堂（Open Multi-Agent Interactive Classroom），沉浸式多 agent 教学 |
| tt-a1i/archify | 生成美观、可验证的架构图 / 工作流 / 时序图的 Agent Skill |
| K-Dense-AI/scientific-agent-skills | 把任意 AI agent 变成 AI Scientist，科研向 #1 Agent Skills 库 |
| k1tbyte/Wand-Enhancer | Wand (WeMod) 应用的 UX / 互操作扩展 |
| majd/ipatool | 命令行搜索 / 下载 App Store 应用包 |
| jingyaogong/minimind | 🧠 2 小时从零训练 64M 参数 LLM |
| Osmantic/ODS | 把 PC/Mac/Linux 变成 AI 服务器（LLM 推理 + 聊天 UI） |
| checkstyle/checkstyle | Java 代码规范开发工具 |
| zhaoxuya520/reverse-skill | 逆向工程 / 授权渗透测试 / 安全研究的 Skill |
| affaan-m/ECC | Agent harness 性能优化系统（Skills / instincts / met） |
| kaifcodec/user-scanner | 🕵️ 邮箱 & 用户名 OSINT 套件 |
| every-app/open-seo | Semrush / Ahrefs 的开源替代品 |
| p-e-w/heretic | 语言模型审查的 fully automatic 移除 |
| handsomestWei/patent-disclosure-skill | 中国专利.skill：专利点挖掘 + 交底书（发明/实用/外观）编写 |
| firecrawl/pdf-inspector | 快速 Rust PDF 解析 / 分类 / 文本抽取库 |
| pollen-robotics/microduck_rl | 面向 Microduck 的 RL 训练环境 |

> 注：Trending 页返回的 repo 字段带 `/stargazers` 后缀与 `&amp;` 实体，已清洗；该页未提供当日 star 增量。

## 6 个 AI 主题榜（近 7 天，按 star 排序 Top 6）

### 1. AI Agent 框架
- **NousResearch/hermes-agent** ⭐238,732 — "The agent that grows with you"
- **Panniantong/Agent-Reach** ⭐76,934 — 给 AI agent 装上「看整个互联网」的眼睛（读/搜 Twitter…）
- **shareAI-lab/learn-claude-code** ⭐75,727 — "Bash is all you need"：类 Claude Code 的 nano agent harness
- **thedaviddias/Front-End-Checklist** ⭐73,979 — 现代前端开发必备清单（人类与 AI 双用）
- **santifer/career-ops** ⭐69,530 — 开源 AI 求职：扫描招聘门户、评估岗位
- **ZhuLinsen/daily_stock_analysis** ⭐64,374 — LLM 驱动多市场股票智能分析（多源行情 + 实时新闻 + 决策看板）

### 2. 大模型（LLM）
- **affaan-m/ECC** ⭐244,921 — agent harness 性能优化系统
- **NousResearch/hermes-agent** ⭐238,732
- **Significant-Gravitas/AutoGPT** ⭐187,027
- **ollama/ollama** ⭐179,823 — 已支持 **Kimi-K2.6 / GLM-5.2 / MiniMax / DeepSeek / gpt-oss** 多模型
- **firecrawl/firecrawl** ⭐174,621 — 搜索 / 抓取 / 交互网页的上下文 API
- **f/prompts.chat** ⭐168,295 — 原 Awesome ChatGPT Prompts

### 3. RAG 检索增强生成
- **open-webui/open-webui** ⭐150,477
- **langchain-ai/langchain** ⭐145,328
- **Shubhamsaboo/awesome-llm-apps** ⭐135,367 — 100+ AI Agents / Skills / RAG 应用
- **Graphify-Labs/graphify** ⭐112,839 — 把代码库 + 文档 + SQL + PDF 变成图谱
- **thedotmack/claude-mem** ⭐92,712 — **每个 agent 的跨会话持久上下文**
- **infiniflow/ragflow** ⭐89,729

### 4. 向量数据库
- **Mintplex-Labs/anything-llm** ⭐65,421
- **meilisearch/meilisearch** ⭐59,146 — 闪电级搜索 API + AI 混合搜索
- **pathwaycom/llm-app** ⭐58,965 — RAG / AI 流水线云模板
- **run-llama/llama_index** ⭐51,935
- **milvus-io/milvus** ⭐45,901
- **VectifyAI/PageIndex** ⭐35,445 — 无向量的、基于推理的 RAG 文档索引

### 5. LLM 模型
- **jingyaogong/minimind** ⭐55,714 — 2 小时训 64M LLM（与 Trending 榜同款）
- **ScrapeGraphAI/Scrapegraph-ai** ⭐30,115
- **The-Pocket/PocketFlow-Tutorial-Codebase-Knowledge** ⭐12,637
- **The-Pocket/PocketFlow** ⭐11,135 — 100 行 LLM 框架，"让 Agent 构建 Agent"
- **OpenSPG/KAG** ⭐9,031 — 逻辑形式引导的推理与检索框架
- **0xPlaygrounds/rig** ⭐8,464 — Rust 模块化可扩展 LLM 应用

### 6. 机器学习
- **tensorflow/tensorflow** ⭐198,087
- **f/prompts.chat** ⭐168,295
- **huggingface/transformers** ⭐164,655
- **rasbt/LLMs-from-scratch** ⭐104,105 — 从零 PyTorch 实现类 ChatGPT LLM
- **pytorch/pytorch** ⭐102,700
- **microsoft/ML-For-Beginners** ⭐89,957 — 12 周 26 课机器学习入门

## 横向观察
1. **Agent Skills 库成独立品类**：archify / scientific-agent-skills / reverse-skill / patent-disclosure-skill 四款 Skill 同日上榜，说明「为 agent 封装可复用能力」正成为开源热点——大鹅可在 Next.js/全栈实战中借鉴这种「Skill 即插件」范式。
2. **轻量 LLM 训练平民化**：minimind（64M / 2h）+ rasbt/LLMs-from-scratch + PocketFlow（100 行框架）形成「从零训 LLM」学习链，适合补强其 ML 背景。
3. **跨会话持久上下文升温**：claude-mem（RAG 榜）与 OpenClaw/CoPaw 长期记忆线共振，Agent 知识管理进入工程落地期。
4. **多模型本地化加速**：ollama 一口气支持 Kimi-K2.6 / GLM-5.2 / MiniMax / DeepSeek / gpt-oss，本地多模型推理生态成熟，利好其「全栈 + 多 Provider 路由」方向。

## 与大鹅相关的可复用点
- **learn-claude-code / hermes-agent / ECC**：agent harness 参考实现，可直接读源码理解「Bash is all you need」式 agent 架构。
- **claude-mem / graphify / ragflow**：持久上下文 / 代码库图谱 / RAG 的工程样板，适合其 Agent 知识管理兴趣。
- **minimind / PocketFlow**：低门槛 LLM 训练与框架范式，补强 ML 实战。
