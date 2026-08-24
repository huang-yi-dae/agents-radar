# AI CLI 工具社区动态日报 2026-08-24

> 生成时间: 2026-08-24 02:30 (GMT+8) | 覆盖工具: 7 个 CLI + Claude Code Skills
> 本日报由 agents-radar 本地自动化生成，所有摘要/对比/撰写均由执行代理人工完成，未调用任何外部大模型 API。

- [Claude Code](https://github.com/anthropics/claude-code)
- [OpenAI Codex](https://github.com/openai/codex)
- [Gemini CLI](https://github.com/google-gemini/gemini-cli)
- [GitHub Copilot CLI](https://github.com/github/copilot-cli)
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-cli)
- [OpenCode](https://github.com/anomalyco/opencode)
- [Qwen Code](https://github.com/QwenLM/qwen-code)
- [Claude Code Skills](https://github.com/anthropics/skills)

---

## 横向对比

# AI CLI 工具社区动态横向对比分析报告（2026-08-24）

## 1. 生态全景

今日最值得记录的不是某个单点功能，而是**赛道节奏出现了清晰的分层固化**：一边是「稳定版日更档」（Claude Code v2.1.241、Codex 首发的稳定版 rust-v0.149.1、Qwen Code 双轨 nightly），另一边是「冻结档」继续拉长（Copilot CLI 停在 08-14 的 v1.0.81-8 已是第 10 天、Kimi 停在 07-16 的 1.49.0 已是第 39 天）。OpenCode 与 Qwen Code 则各自用「PR 洪流」证明社区贡献端的活跃——OpenCode 今日 35 个新 PR、Qwen Code 高达 61 个新 PR，是全场唯二把「外部贡献」当主引擎的工具。

一个贯穿全场的隐性主线是：**信任问题从「模型够不够聪明」转向「失败是否可归因、安全边界是否真生效」**。Claude Code #77136（重复修辞腔调，今日已累积 **458👍 / 96💬**）持续发酵；Codex #13733（后台轮询空耗 token，35👍）与 OpenCode #20695 的「Memory Megathread」（162👍 / 136💬）指向同一焦虑——**用户开始用脚投票测量「我付的钱到底买到了什么」**。

## 2. 各工具活跃度对比（近 24h）

| 工具 | 活跃 Issues（新建） | PR（新建） | Releases（近期） |
|------|-------------------|-----------|----------------|
| Claude Code | 100+（27 条新建） | 0（仓库不开放外部 PR） | **v2.1.241（08-23）**、v2.1.240（08-22） |
| OpenAI Codex | 100+（34 条新建） | 5（新建） | **rust-v0.149.1（08-23 稳定版）**、rust-v0.150.0-alpha.7、0.149.0-alpha.4.3 |
| Gemini CLI | 100+（5 条新建） | 5（新建） | v0.56.0-nightly.20260824 |
| GitHub Copilot CLI | 34（10 条新建） | 1（新建） | v1.0.81-8（08-14，**10 天未发新版**） |
| Kimi Code CLI | 7（0 条新建） | 1（新建） | 1.49.0（07-16，**39 天未发新版**） |
| OpenCode | 100+（40 条新建） | 35（新建） | v1.18.21 / v1.18.20（08-21） |
| Qwen Code | 100+（3 条新建） | **61（新建）** | v0.22.0-nightly.20260824、cua-driver-rs-v0.20.0 |
| Claude Code Skills | 35（0 条新建） | 7（新建） | — |

> 读表提示：Claude Code / Codex / Gemini / OpenCode / Qwen 的 issue 计数触及 API 单页上限（100），其中相当比例是历史 issue 被 bot 刷新标签，故上表额外标注「新建」列——**新建数才是当日真实增量**。按此口径，Qwen Code 以 61 个新 PR 居首，OpenCode 以 40 个新 issue 紧随其后，Claude Code 27 条新 issue 居第三。

## 3. 共同关注的功能方向

- **安全护栏的「纸面承诺」正在被逐条击穿**：Claude Code #89204「HTTPS CONNECT 隧道下 `allowedDomains` 网络白名单未生效」是今天最硬的安全漏洞——白名单形同虚设；#89202「两个 URL 相同的 OAuth HTTP MCP server 被静默去重，暴露错误 server」则属于多 server 配置下的静默错误。Claude Code Skills 今日 7 个新 PR 几乎全是安全修复：#1642（修复 `run_eval` 路径穿越）、#1638（`webapp-testing` 移除 `shell=True` 防命令注入）、#1639（PDF 填充拒绝覆盖输入文件）、#1640（mcp-builder 防路径穿越）。可以概括为：**Skills 生态正从「跑得通」进入「跑得可信」阶段**，而评测/工具自身的安全是第一道门。
- **记忆与上下文隔离仍是全赛道未完工的地基**：OpenCode #20695「Memory Megathread」以 162👍 / 136💬 成为该仓库历史第一热帖，今日继续有新关联 issue；CoPaw #7222「QwenPaw 后端长运行内存无界增长至 20GB+」、OpenCode #44651 等指向同一事实——**记忆/状态的可控性是各家都没做完的功课**。Claude Code #89205「2.1.237 的定时任务会话进程仍泄漏、每个孤儿进程空转」则把「并发会话隔离」问题摆上台面。
- **Windows 依旧是全赛道公摊技术债**：Codex #40231「Windows app-server 在命令执行中被 `STATUS_CONTROL_C_EXIT (0xC000013A)` 杀死」、#40395「macOS 桌面端每次对话后登出」、#40392「0.149 回归：命名权限 profile 绑定被覆盖」构成 Codex 今日的稳定性三连击；Copilot CLI #4570「Windows 插件安装报 Access is denied (os error 5)」；OpenCode #44651「Windows 版 IDE 难用到令人崩溃」。反向对照的是 OpenCode PR #44388「为桌面端加上原生 Windows 任务栏徽标」——**把 Windows 当一等公民做**仍是差异化切口。
- **工具结果的「可观测 / 可折叠」成为体验分水岭**：Codex #39903（32👍）要求「可关闭『Ran N commands』折叠、始终展示已执行命令」；Qwen Code #9934「MCP 工具结果在 transcript 中永远全量渲染、从不折叠」；Copilot CLI #4572「后台压缩可能丢失已完成的并行 GPT 工具结果并触发 HT（幻觉式补全）」。共性诉求已经明确：**失败与中间过程必须可见、可归因，不能既扣了 token 又当成「干净结束」**。

## 4. 差异化定位

- **Claude Code**：v2.1.241 保持日更，工程节奏没问题，但**声誉侧承压最重**。#77136（458👍）指控输出腔调劣化、#65961（147👍）「默认写出啰嗦代码注释、无视停止指令」、#47509（117👍）「Team 计划需要 Max 20x 等效档位」。今日新 issue 集中在安全与隔离：#89204（allowedDomains 未生效）、#89205（定时任务泄漏）、#89206（会话上下文显示账号邮箱与登录账号不一致）。其核心矛盾已从「功能够不够」变成**「我付费买到的能力是否在悄悄缩水 / 安全边界是否真生效」**，这类问题只能靠透明度而非补丁解决。
- **OpenAI Codex**：今日**发布首个稳定版 rust-v0.149.1**（此前连发多版 alpha），是全场版本治理最稳的一步。社区最想要的仍是跨端连续性——#28919（44👍）「Windows 缺失『控制其他设备』选项卡」、#21803（32👍）「Projects/Chats 跨设备同步」。但激进迭代的代价清晰：#40231 / #40392 / #40395 一类回归同日出现，#40390「桌面端不消除 server 发起的 MCP 询问」暴露交互闭环缺陷。定位是**OpenAI 全端统一入口，用稳定性换速度，今日稳定版是重要正分**。
- **Gemini CLI**：nightly 照常滚（v0.56.0-nightly.20260824），今日几乎纯文档/CI 节奏——5 条新 issue 全是 docs/CI（#29016 设置块缺 extensions 分类、#29014 六个工作流无显式 permissions、#29010 文档引用了已移除的 `--experimental-zed-integration` 等），5 条新 PR 含 #29008「在 `getSafeGitEnv` 中剥离影响执行的 `GIT_*` 环境变量」。存量痛点仍卡在 #21409「Generalist agent 挂起」（8👍）。**一个安静但干净的维护日**，没有新功能也没有事故。
- **GitHub Copilot CLI**：**10 天未发新版**，issue 总量仅 34 条，诉求高度收敛：#4578 / #4580「让 `/fork` 打开新终端并加 `copilot --fork`」、#4577 / #4579「`/ask``-style 多轮对话」、#4576「`includeCoAuthoredBy:false` 未被 task 子 agent 继承」。今日新开 #4572「后台压缩丢失并行 GPT 工具结果引发 HT」是典型的 agent 可信度问题。定位仍是**企业受管环境入口，模型自由度是其最大张力**。
- **Kimi Code CLI**：**39 天未发新版，今日 0 条新建 issue，全赛道声量最低**。唯一动作是 PR #2616「Add Build Remote Agent phone pairing」——与 PicoClaw #3344、NanoClaw #3494 是同源的「远程 Agent 手机配对」改动，疑似上游模板同步。#1283「Memory System 跨会话持久上下文」（27💬）仍是该仓库最高优先级诉求，但 39 天无新版本意味着**诉求长期得不到响应**。
- **OpenCode**：**今日新建 issue（40）与新建 PR（35）双高，是社区活跃度冠军**。既有高赞 #20695「Memory Megathread」（162👍/136💬）、#7790「SSH 远程连接 OpenCode Desktop」（110👍）、#34498「尊重 SKILL.md 的 `disable-model-invocation:true`」（55👍）。新 PR 组合能看出方向非常「工程 + 多端」：#44388（原生 Windows 任务栏徽标）、#44683（app 排队并引导后续 prompt）、#44634（原生 structured output 配合 thinking）、#44690（stats 工具摘要优化）。问题侧则集中在网络错误归因（#44379 Ox Alpha Free 的 `finish_reason:network_error`、#44528 18💬 的 network error）与 Windows 体验。一句话：**外部贡献最旺，但稳定性债也最显**。
- **Qwen Code**：**PR 体系工业化程度全场第一（61 条活跃 / 61 条新建），且今日发布 v0.22.0-nightly.20260824 与 `cua-driver-rs-v0.20.0`**。高讨论 PR 集中在权限与评测内核：#9829（让 `permissions.allow` 真正收窄发给模型的工具 schema，7💬）、#9761（review 保留延后建议、可恢复，18💬）、#9728（修复 Windows/macOS 测试通道失败，32💬）、#9931（CI workflow-size 棘轮只作用于增大的 PR）。今日新 issue 偏细节体验：#9934「MCP 结果永不折叠」、#9927「Artifact updatedAt 在内容变更后仍等于 createdAt」、#9928「置顶任务无法分配到项目分组」。**未见大的体验事故，处于稳扎稳打的打磨期**。
- **Claude Code Skills**：今日主题就是**安全自净**。7 个新 PR 几乎全是漏洞修复（路径穿越 ×2、命令注入 ×1、PDF 覆盖 ×1、mcp-builder 路径穿越 ×1），另含 #1635 / #1636 对 `claude-api` skill 的描述长度与 token 补丁。可以概括为：**Skills 正在补齐「可验证、可信」这一环**，且修复速度明显快于 feature 推进。
