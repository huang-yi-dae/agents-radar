# 开源 AI 趋势日报（2026-09-02）

> 生成时间：2026-09-02 02:30 CST ｜ 数据窗口：GitHub Trending 当日榜 + 6 个 AI 主题近 7 天（pushed:>2026-08-26）
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> 说明：GitHub Trending 页面当日未暴露「当日 star 增量」字段（仅显示累计 star），下方列出项目名与简介；6 个主题用 `gh search repos` 按 star 排序取近 7 天活跃仓库。

## 今日总览

Trending 榜呈现「**开源 Claude Code 替代 + Agent Skills 库 + 轻量 LLM 训练/推理**」三股潮流：**Gitlawb/openclaude（开源 Claude Code 替代）**、**Imbad0202/academic-research-skills / K-Dense-AI/scientific-agent-skills / handsomestWei/patent-disclosure-skill（三款科研向 Agent Skills）**、**jingyaogong/minimind（2 小时训 64M LLM）**、**unclecode/crawl4ai（AI 爬虫）**、**affaan-m/ECC（agent harness 性能优化）** 直接呼应大鹅「可复用进 Next.js/全栈实战」与「Agent 知识管理」兴趣。6 个主题榜里，**obra/superpowers（⭐280k）成为 AI Agent 框架新晋顶流**，明确主打「agentic skills framework」；**repomix（⭐28k）把整个仓库打包成单文件**——正是编码 agent 喂上下文的高频刚需；**HKUDS/nanobot（⭐47k，即 OpenClaw peer）** 入榜印证其生态热度。

## GitHub Trending 当日榜（Top 15）

| 项目 | 简介（清洗自 Trending 页） |
|------|--------------------------|
| Gitlawb/openclaude | 开源的 Claude Code 替代实现（社区复刻） |
| Imbad0202/academic-research-skills | 学术科研向 Agent Skills 集 |
| THU-MAIC/OpenMAIC | 开放多智能体互动课堂（Open Multi-Agent Interactive Classroom） |
| iv-org/invidious | 开源 YouTube 前端 / 视频抓取 |
| jingyaogong/minimind | 🧠 2 小时从零训练 64M 参数 LLM |
| debpalash/VoiceStudio | 语音合成 / 配音工作室工具 |
| 3b1b/manim | 数学动画引擎（Manim） |
| firecrawl/pdf-inspector | 快速 Rust PDF 解析 / 分类 / 文本抽取 |
| browser-use/video-use | 浏览器自动化视频生成 / 操控 |
| K-Dense-AI/scientific-agent-skills | 把任意 AI agent 变成 AI Scientist 的科研 Skills 库 |
| handsomestWei/patent-disclosure-skill | 中国专利 .skill：专利点挖掘 + 交底书编写 |
| VoltAgent/awesome-design-md | 设计向 Markdown 资源精选 |
| averygan/reclip | 剪贴板 / 录屏相关工具 |
| affaan-m/ECC | Agent harness 性能优化系统（Skills / instincts / met） |
| unclecode/crawl4ai | 🕷️ 面向 AI 的网页爬取与结构化提取 |

> 注：Trending 页返回的 repo 字段带 `/stargazers` 后缀与 `&amp;` 实体，已清洗；该页未提供当日 star 增量。

## 6 个 AI 主题榜（近 7 天，按 star 排序 Top 6）

### 1. AI Agent 框架
- **obra/superpowers** ⭐280,362 — "An agentic skills framework & software development methodology that works"
- **langchain-ai/langchain** ⭐145,439 — The agent engineering platform
- **crewAIInc/crewAI** ⭐57,958 — 角色扮演、自主 AI agent 编排框架
- **HKUDS/nanobot** ⭐47,618 — 超轻量、自托管的个人 AI agent 框架（即 OpenClaw peer）
- **heygen-com/hyperframes** ⭐43,570 — Write HTML, Render video, Built for agents
- **langchain-ai/langgraph** ⭐40,868 — Build resilient agents

### 2. 大模型（LLM）
- **sgl-project/sglang** ⭐33,049 — 高性能 LLM 服务框架
- **yamadashy/repomix** ⭐28,158 — 📦 把整个仓库打包成单一文件（编码 agent 喂上下文刚需）
- **NVIDIA/TensorRT-LLM** ⭐14,525 — TensorRT LLM 的易用 Python API
- **bitsandbytes-foundation/bitsandbytes** ⭐8,451 — 通过 k-bit 量化让 LLM 更易用
- **guardrails-ai/guardrails** ⭐7,341 — 为 LLM 加护栏
- **ModelTC/LightLLM** ⭐4,256 — Python 实现的 LLM 推理与服务

### 3. RAG 检索增强生成
- **infiniflow/ragflow** ⭐89,836 — 领先的开源 RAG 引擎
- **HKUDS/LightRAG** ⭐39,310 — [EMNLP2025] 简单快速的 RAG
- **microsoft/graphrag** ⭐35,775 — 基于图谱的模块化 RAG 系统
- **NirDiamant/RAG_Techniques** ⭐29,321 — 各种高级 RAG 技术合集
- **GiovanniPasq/agentic-rag-for-dummies** ⭐3,996 — 用 LangGraph 构建模块化 Agentic RAG
- **NirDiamant/Controllable-RAG-Agent** ⭐1,622 — 可控 RAG agent

### 4. 向量数据库
- **redis/redis** ⭐76,170 — 实时数据应用，现已支持向量
- **milvus-io/milvus** ⭐45,919 — 高性能、云原生向量数据库
- **pingcap/tidb** ⭐40,480 — 为不可预测的 agentic 负载而生的 ACID 数据库
- **The-Vibe-Company/quivr** ⭐39,444 — 把 GenAI 集成进应用的有主见 RAG
- **qdrant/qdrant** ⭐34,320 — 高性能、大规模向量数据库与向量检索
- **weaviate/weaviate** ⭐16,776 — 存储对象与向量的开源向量数据库

### 5. LLM 模型
- **lonePatient/awesome-pretrained-chinese-nlp-models** ⭐5,584 — 高质量中文预训练/大模型集合
- **Nixtla/nixtla** ⭐3,999 — TimeGPT-1：生产就绪的时间序列基础模型
- **keras-team/keras-hub** ⭐987 — Keras 3 预训练模型中心
- **quic/efficient-transformers** ⭐98 — 便捷移植预训练模型与检查点
- **IMvision12/ZeroModels** ⭐15 — Keras 3 多模态预训练模型集合
- **Thrillcrazyer/LoopUS** ⭐11 — 把预训练 LLM 重塑为 Loops 的论文官方仓库

### 6. 机器学习
- **tensorflow/tensorflow** ⭐198,347 — 人人可用的开源机器学习框架
- **huggingface/transformers** ⭐164,702 — 🤗 最先进 ML 的模型定义框架
- **josephmisiti/awesome-machine-learning** ⭐74,238 — 精选 ML 框架/库清单
- **scikit-learn/scikit-learn** ⭐67,122 — Python 机器学习
- **gradio-app/gradio** ⭐43,449 — 用 Python 构建并分享 ML 应用
- **lutzroeder/netron** ⭐33,432 — 神经网络/深度学习模型可视化工具

## 横向观察
1. **开源 Claude Code 替代成新热点**：Gitlawb/openclaude 登 Trending 榜首，叠加 obra/superpowers（280k，agentic skills framework）的爆发，说明「把 agent 能力封装成可复用 skills + 开源替代闭源编码工具」正成为社区主线——大鹅可在 Next.js/全栈实战中借鉴这种「Skill 即插件」范式。
2. **Agent Skills 库三连击**：academic-research-skills / scientific-agent-skills / patent-disclosure-skill 同榜，科研向 skills 品类升温，与 OpenClaw/CoPaw 的长期记忆线共振。
3. **轻量 LLM 训练平民化**：minimind（64M / 2h）+ repomix（仓库单文件打包，编码 agent 刚需）+ LightLLM/sglang（推理服务）构成「从零训 + 高效推理 + 上下文打包」学习链，适合补强 ML 与编码 agent 实战。
4. **向量/图谱 RAG 基础设施成熟**：redis 已原生支持向量，milvus/qdrant/weaviate + ragflow/LightRAG/graphrag 形成完整 RAG 选型光谱——多 Provider 路由与持久上下文是其全栈 + Agent 知识管理方向的直接积木。

## 与大鹅相关的可复用点
- **openclaude / superpowers / nanobot**：开源编码 agent 与 skills 框架参考实现，可直接读源码理解「Bash is all you need」式 agent 架构与 skills 插件范式。
- **repomix / crawl4ai / firecrawl-pdf-inspector**：仓库打包、网页结构化提取、PDF 解析——编码 agent 与 RAG 管线的工程利器，适合其全栈 agent 项目。
- **ragflow / LightRAG / graphrag / milvus / qdrant**：持久上下文与代码库图谱/RAG 的工程样板，契合 Agent 知识管理兴趣。
- **minimind / sglang / LightLLM**：低门槛 LLM 训练与高效推理，补强 ML 实战。
