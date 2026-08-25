# AI CLI 工具社区动态日报 2026-08-25

> 生成时间: 2026-08-25 02:30 (GMT+8) | 覆盖工具: 7 个 CLI + Claude Code Skills
> 数据来源: `gh api` 近 24h 原始抓取（窗口自 2026-08-24T00:00:00Z 起），未调用任何 LLM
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

# AI CLI 工具社区动态横向对比分析报告（2026-08-25）

## 1. 生态全景

今日最值得记录的不是单点功能，而是**「发版日更档」与「冻结档」的断层进一步拉大**：

- **今日发版档**：Claude Code **v2.1.245**、Codex **rust-v0.150.0-alpha.9**（及 alpha.8）、Gemini CLI **v0.57.0-preview.1** + nightly、OpenCode **v1.18.23**、Qwen Code **nightly.20260825**、EasyClaw **v1.8.115**、LobsterAI **2026.8.25** 全部在 08-25 当天或前一日释出——活跃项目把「日更」做成了默认节奏。
- **冻结档**：Copilot CLI 停在 **v1.0.81-9（08-14，已 11 天）**、Kimi 停在 **1.49.0（07-16，已 40 天）**、PicoClaw nightly（07-02）、TinyClaw v0.0.20（03-26）、ZeptoClaw v0.9.2（04-07）——这些仓库的「沉默」已从偶发变成结构性。

另一个贯穿信号是 **「PR 工厂」分层固化**：OpenCode 今日 **39 个新 PR**、Qwen Code **48 个新 PR**，二者是外部贡献最旺的双引擎；Codex 9 PR、Agent 侧的 CoPaw 33 PR / NanoClaw 34 PR 次之。Claude Code 今日仅 3 个新 issue、0 PR（仓库不开放外部 PR），其高赞舆情（#77136 输出腔调，458👍）余热未散但今日无新增燃料——**声量向「代码贡献端」集中，而非「讨论端」**。

安全治理继续从「纸面承诺」下沉到「执行层可信」：Skills 今日 7 个新 PR 几乎全是安全/治理（HOL Guard 安全 skill、综合安全修复、run_eval 路径穿越修复）；Codex 的 Windows sandbox/exec 回归、NanoClaw 的 credential 步骤修复、Zeroclaw 的 git allowed roots 修复同属这一命题。

## 2. 各工具活跃度对比（近 24h）

| 工具 | 活跃 Issues（新建） | PR（新建） | Releases（近期） |
|------|-------------------|-----------|----------------|
| Claude Code | 100+（3 新建） | 0（仓库不开放外部 PR） | **v2.1.245（08-25）**、v2.1.241（08-23） |
| OpenAI Codex | 100+（36 新建） | 9（新建） | **rust-v0.150.0-alpha.9（08-25）**、alpha.8（08-24）、v0.149.1（08-23 稳定版） |
| Gemini CLI | 100+（0 新建） | 0（新建） | v0.57.0-preview.1（08-24）、v0.56.0-nightly.20260825 |
| GitHub Copilot CLI | 59（23 新建） | 0（新建） | v1.0.81-9（08-14，**11 天未发新版**） |
| Kimi Code CLI | 3（0 新建） | 0 | 1.49.0（07-16，**40 天未发新版**） |
| OpenCode | 100+（34 新建） | **39（新建）** | **v1.18.23（08-25）**、v1.18.22（08-24） |
| Qwen Code | 100+（7 新建） | **48（新建）** | v0.22.0-nightly.20260825 |
| Claude Code Skills | 20（2 新建） | 7（新建） | — |

> 读表提示：Claude Code / Codex / Gemini / OpenCode / Qwen 的 issue 计数触及 API 单页上限（100），其中相当比例是历史 issue 被 bot 刷新标签，故上表额外标注「新建」列——**新建数才是当日真实增量**。按此口径，Qwen Code 以 48 个新 PR 居首、OpenCode 以 34 个新 issue 紧随其后、Codex 以 36 个新 issue 居第三。

## 3. 共同关注的功能方向

- **安全护栏的「工程化」加速**：Skills 今日 7 PR 几乎全是安全/治理——#1649「综合稳定性+验证+安全+文档修复」、#1648「新增 HOL Guard 安全 skill」、#1642「skill-creator 防 run_eval 路径穿越」、#1645「claude-academy 插件」。Codex #40617「elevated 模式下 Windows sandbox 错误」、#40596「unified exec 失败 helper_unknown_error」、NanoClaw #3525「修复盲 agent-scope prompt 与 OneCLI credential 步骤」、Zeroclaw #10337「git 操作遵守 allowed roots」——**信任问题正从模型层下沉到「谁能在什么环境执行什么」的执行层**。
- **记忆/会话持久化进入架构级投入**：OpenCode 今日一组 PR 直接把「持久 PTY 服务」落地——#44970（嵌入持久 PTY 服务二进制）、#44971（TUI 持久会话终端）、#44969（server 持久 PTY daemon API）；NanoBot #5537（跨 turn 持久化会话焦点）、Qwen Code #9895（scoped workspace memory tasks）、#9838（当前会话定时任务）。Moltis #1236（限定本地 embedding 批次）是同一地基的另一面——**记忆/状态的可控性是全赛道仍在浇筑的地基**。
- **「少即是可控」的可观测诉求延续**：Codex #40619「手动 compact 反而让 context 变大」、#40613「保留 pending input 避免终端 turn 错误后丢失」——用户仍在和「压缩/上下文」的不确定性搏斗；Copilot #4588「非 Anthropic 模型被禁用 Tool search（MCP tool deferral）」则指向模型自由度这一老张力。
- **Windows 技术债依旧公摊**：Codex #40596 / #40617 的 Windows sandbox/exec 错误、#40608「拖拽图片触发 WebSocket 10054」、CoPaw #7296「OpenAI Responses 多轮 400」、Copilot #4588（同上）——**Windows 端的执行/兼容仍是各家共同背的债**。

## 4. 差异化定位

- **Claude Code**：v2.1.245 日更无压力，但今日新建 issue 仅 3 条且都是「数据/连接」类缺陷——#89544（重装后侧边栏会话为空、但磁盘数据完整）、#89546（Web 会话卡在 "Start Claude Code"）、#89545（缺失 wake 通知 handler 导致 stale socket）。没有新的高赞舆情，#77136（458👍 输出腔调）余热未散但今日无新增。核心矛盾仍是**「付费买到的能力是否缩水 / 安全边界是否真生效」**，只能靠透明度缓解。
- **OpenAI Codex**：今日连发 rust-v0.150.0-alpha.9 / alpha.8，稳定版 v0.149.1（08-23）已稳住口碑。社区第一诉求仍是跨端连续性——#20500「支持多命名账户」（134👍，全场最高赞）、#28919「Windows 缺 control-other-devices 选项卡」（45👍）。但稳定性债清晰：#40617 / #40596 / #40608 一类 Windows 回归同日出现。定位是**OpenAI 全端统一入口，用稳定性换速度，alpha 频密是双刃**。
- **Gemini CLI**：nightly v0.56.0.20260825 + preview v0.57.0-preview.1 照常滚，但今日 **0 新建 issue / 0 新建 PR**——一个干净的维护日，无事故也无新功能。存量痛点仍卡在 #21409「Generalist agent 挂起」（8👍）。
- **GitHub Copilot CLI**：虽 **11 天未发新版**，但今日新建 issue 高达 23 条（CLI 中仅次于 OpenCode/Qwen/Codex），诉求高度收敛在体验细节——#4596（system prompt 仍让模型用 grep/glob/view/ls）、#4589（状态栏显示原始 token 数）、#4585（SSH remote 无法验证 origin 时本地会话被阻）、#4588（非 Anthropic 模型禁用 Tool search）。定位仍是**企业受管入口，模型自由度是其最大张力**。
- **Kimi Code CLI**：**40 天未发新版，今日 0 新建 issue，全赛道声量最低**。仓库仅 3 条 issue 在窗口内更新、无新 PR，#1283「Memory System 跨会话持久上下文」（27💬）仍是最高优先级诉求但长期得不到响应。
- **OpenCode**：**今日新建 issue（34）/ PR（39）双高，是外部贡献最旺的 CLI**。持久 PTY 服务三连 PR 是架构级动作；另含 #44994「无法自定义 Projects」、#44716「桌面端消息排队可视化」。问题侧 #44917「provider 上游请求失败」、#37692「Kitty 键盘协议 Windows 不可用」。一句话：**贡献最旺、架构投入最大，但稳定性债也最显**。
- **Qwen Code**：**PR 体系工业化程度全场第一（48 条新建 PR）**，nightly 日更。方向集中在 daemon/记忆内核——#9895（scoped workspace memory tasks）、#9838（当前会话定时任务）、#10011（web-shell 持久化 reasoning effort）、#10024（web-shell 托管 HTML artifact）。#9638（teammate 消息在工具轮边界投递，27💬）是近期高讨论 PR。定位是**把 Agent 的「记忆/调度/托管」做成平台**。
- **Claude Code Skills**：今日主题 **安全 + 学院化**——#1648 新增 HOL Guard 安全 skill、#1649 综合安全/稳定性/文档修复、#1645 claude-academy 插件（academy-guide skill + MCP）。可概括为：**Skills 正从「能跑」进入「可信 + 可教」阶段**。
