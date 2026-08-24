# OpenClaw 生态社区动态日报 2026-08-24

> 生成时间: 2026-08-24 02:30 (GMT+8) | 覆盖: OpenClaw + 12 个 peer 项目
> 本日报由 agents-radar 本地自动化生成，所有摘要/对比/撰写均由执行代理人工完成，未调用任何外部大模型 API。

- [OpenClaw](https://github.com/openclaw/openclaw)
- [NanoBot](https://github.com/HKUDS/nanobot)
- [Zeroclaw](https://github.com/zeroclaw-labs/zeroclaw)
- [PicoClaw](https://github.com/sipeed/picoclaw)
- [NanoClaw](https://github.com/qwibitai/nanoclaw)
- [NullClaw](https://github.com/nullclaw/nullclaw)
- [IronClaw](https://github.com/nearai/ironclaw)
- [LobsterAI](https://github.com/netease-youdao/LobsterAI)
- [TinyClaw](https://github.com/TinyAGI/tinyclaw)
- [CoPaw](https://github.com/agentscope-ai/CoPaw)
- [Moltis](https://github.com/moltis-org/moltis)
- [ZeptoClaw](https://github.com/qhkm/zeptoclaw)
- [EasyClaw](https://github.com/gaoyangz77/easyclaw)

---

## 跨生态对比

# OpenClaw 跨生态对比分析报告（2026-08-24）

## 1. 生态全景

今日是 OpenClaw 生态的**「集中发版日」**——OpenClaw 本体（v2026.8.1-beta.3）、NanoClaw（v2.3.0）、CoPaw（v2.1.1-beta.2）、Moltis（20260824.01）**四个项目同日释出新版本**。这在过去一周的「周一效应」里并不罕见，但今日密度最高。

另一贯穿信号是**安全治理持续从「加开关」走向「重构信任模型」**：OpenClaw 今日最高讨论 PR #99530「修复(exec)：对 OpenClaw 生命周期命令要求审批」（44💬）把「谁能动生命周期」做成强制确认；Moltis #1179「(gateway) 验证节点配对签名」、Zeroclaw #10321「浏览器 PKCE 与跨端注册 API」、#10307「统一配对码策略、更强默认」都是同一命题的工程落地。配合 CLI 侧 Claude Code Skills 今日 7 个安全 PR，可以确认：**整个 AI Agent 赛道正在把「可信执行」当作下一阶段的基础设施**。

活跃度分布延续强烈两极：今日 **OpenClaw（35 PR）、NanoClaw（43 PR）、CoPaw（18 PR）、Zeroclaw（23 PR）、Moltis（6 PR）** 领跑；而 **NullClaw（3 issue / 0 PR）、TinyClaw（0/0）、ZeptoClaw（1 issue / 0 PR）、EasyClaw（0/0）** 继续滑向事实性停更（最新 release 分别为 05-29、03-26、04-07、08-23 但无公开协作）。

## 2. 各项目活跃度对比（近 24h）

| 项目 | 活跃 Issues（新建） | PR（新建） | 最新 Release | 状态判断 |
|------|-------------------|-----------|-------------|---------|
| **OpenClaw** | 100+（7） | 35（35） | **v2026.8.1-beta.3（08-24）** | 今日发版 + 高强度打磨 |
| **NanoClaw** | 72（5） | **43（43）** | **v2.3.0（08-24）** | 载入日发版，多端驱动 |
| **Zeroclaw** | 100+（7） | 23（23） | v0.8.4（08-02） | PR 量第四，安全/网关推进 |
| CoPaw | 100+（15） | 18（18） | **v2.1.1-beta.2（08-24）** | 今日发版，内存/会话问题 |
| Moltis | 17（0） | 6（6） | **20260824.01（08-24）** | 今日发版，媒体/内存边界 |
| IronClaw | 51（12） | 11（11） | ironclaw-v1.3.0（08-19） | dogfooding 双线 |
| NanoBot | 28（2） | 11（11） | v0.3.0（07-25） | 可观测性重构 |
| LobsterAI | 19（0） | 7（7） | 2026.8.18 | UI/库打磨 |
| PicoClaw | 11（0） | 1（1） | nightly（07-02） | 静默，仅同步 PR |
| NullClaw | 4（3） | 0（0） | v2026.5.29（05-29） | 半停更 |
| TinyClaw | 0（0） | 0（0） | v0.0.20（03-26） | 停更 |
| ZeptoClaw | 1（1） | 0（0） | v0.9.2（04-07） | 停更 |
| EasyClaw | 0（0） | 0（0） | v1.8.114（08-23） | 纯发布流水线 |

> 读表提示：OpenClaw / Zeroclaw / CoPaw / NanoClaw 的 issue 触及 100 上限，故标注「新建」列。EasyClaw 在 08-21~08-23 连发 v1.8.108~v1.8.114 共 7 个版本但 issue/PR 均为 0——**纯发布流水线，无公开协作痕迹**（其 release 实际指向 `gaoyangz77/rivonclaw`，仓库已改名）。

## 3. 共同关注的功能方向

- **生命周期与权限的「强制审批」成为新共识**：OpenClaw #99530（44💬）要求对 OpenClaw 自身生命周期命令加审批，是今日跨生态讨论度最高的改动；Moltis #1179 校验节点配对签名、Zeroclaw #10307 统一配对码策略，方向一致——**把「谁能动什么」做成一等公民**。这与 CLI 侧 Claude Code #89204（白名单未生效）形成呼应：信任问题正从模型层下沉到执行层。
- **「远程 Agent 手机配对」同源改动横扫多仓**：Kimi #2616、PicoClaw #3344、NanoClaw #3494 是同一份「Build Remote Agent phone pairing (gbr/1)」改动，明显来自共享上游模板——说明各 Claw 分支仍在同步底层脚手架，社区分化尚未彻底。
- **内存与状态的可控性集体承压**：CoPaw #7222「QwenPaw 后端长运行内存无界增长至 20GB+」、Moltis #1179 之外的 #1236「限定本地 embedding 编码批次」、OpenCode #20695（CLI 侧）指向同一事实——**记忆/状态的可控性是全赛道未完工的地基**。
- **Apple Container 作为新沙箱标准化信号**：NanoClaw #3503「Apple Container 会话驱动（driver 体系首个 overlay）」与 Moltis #1237「将 Apple container 标识符限定在 64 字符」同日出现，预示 **macOS 端容器化执行正在成为多项目的共同赌注**。

## 4. 差异化定位

- **OpenClaw（本体）**：今日发 beta.3，重心在「可靠性修复」而非新功能。新 issue 全是真实缺陷：#128720「零渠道投递的中断 turn 永不重试」、#128714「同一 turn 内重复工具调用被静默丢弃、turn 被报为不完整」、#128718「/codex 模型污染外层会话运行时」、#128719「/codex bind 在当前会话命令运行上自锁」、#128706「仅工具插件在 Gateway 导入但白名单工具未暴露」、#128711「LINE Flex 动作标签 21–40 字符被截断到 20」、#128707「Node worker 启动 ID 可能与 turn ID 偏离」。PR 侧 #128635「sqlite 只读快照存入私有用户缓存」、#128370「codex 升级到 app-server 0.149.0」、#128721「llama-cpp 保留托管本地 embedding 批次能力」均为底层加固。定位仍是**最完整的多端 Agent 操作系统**，但「消息/工具可靠性」是其长期债。
- **NanoClaw**：今日发 v2.3.0（43 PR 载入），方向是「多端接入 + 驱动体系」。#3503 Apple Container 驱动、#3502 打包 Mattermost 适配器 skill、#3501 在 README 提及 Dial 频道、#3499 修复更新控制器符号链接、#3496 repin 到 hardened-2026-08-23。问题侧 #3497「better-sqlite3 13 在 macOS 段错误需 Node ≥22.14.0」、#3498「update-nanoclaw 在 macOS 退出 0 但实际未运行」、#3457「session-db 重试投递 UNIQUE 约束崩溃」——**快速扩张下的依赖与升级健壮性**。
- **Zeroclaw**：23 个新 PR，集中在「SOP 序列化 + 浏览器注册 + 网关配对」。#10318「并发 SOP 编写写入序列化」、#10316「SOP 步预算耗尽可能把已接受取消覆盖为 Failed」、#10315「重加浏览器注册前端（不带手搓 TLS）」、#10321「浏览器 PKCE 与跨端注册 API（#8289 stage 5）」、#10307「统一配对码策略、更强默认」。定位是**最重「安全与流程严谨」的 Claw 分支**。
- **CoPaw**：今日发 v2.1.1-beta.2（18 PR），但问题密度也高——#7222 内存 20GB+、#7231 控制台消息发错会话、#7242 仪表盘 6 分钟才加载、#7241 codex 智能体只能用 GPT5.5、#7240 `ctx.workspace=None`、#7228 应用市场悬停仍显示「安装」。PR #7234 恢复周期性 ReMe 索引压缩、#7250 修复本地测试 runner 漏跑套件并报假成功、#7237 冻结会话身份。定位偏向**中文社区 Qwen 系多 Agent 工作台**，扩张快、稳定性债同步累积。
- **Moltis**：今日发 20260824.01，6 个 PR 全是边界收敛：#1233 限定 WhatsApp 入站媒体下载、#1236 限定本地 embedding 批次、#1237 Apple container 标识符 64 字符、#1238 共享 Slack 频道配置工具、#1234 物化递归 bundled sidecar、#1235 规范化内置后端配置。定位是**小而稳的「边界克制」派**。
- **IronClaw**：v1.3.0（08-19）之后进入 dogfooding 节奏——#7848「每日失败分类（08-24）」、#7843「08/24–08/30 dogfooding & QA」、#7841 Telegram 配置死路、#7840 Slack 连接引导缺口、#7830 Notion 扩展安装失败、#7829 Gmail web UI 授权弹窗消失。PR #7847「持久化创建后停止 automations 编写」、#7846 退役遗留审批回退、#7810 沙箱声明式凭证绑定。定位是**NEAR/产品反馈驱动的成熟分支**，把「上手即崩」当成头号bug。
- **NanoBot**：v0.3.0（07-25）之后纯 PR 驱动——#5505 加 AnySearch 搜索 provider、#5495 加原生 Linear agent 频道、#5504 暴露模型重试状态、#5503 保序消息、#5502 Ctrl+C 后保留 shell、#5501 全访问时禁用命令守卫、#5500 codex 复用 TLS、#5498 统一 onboarding。定位是**HKUDS 学术系多 Agent 工作台**，偏可观测性与接入广度。
- **LobsterAI**：7 个 PR 全是 UI/库打磨（图标 URL、登录引导、缩略图生命周期、文件分享收藏、cowork 消息选择、插件模态）。网易有道系，节奏稳但声量低。
- **PicoClaw**：仅 1 个同步 PR（#3344 手机配对），nightly 停在 07-02，实质静默。
- **NullClaw / TinyClaw / ZeptoClaw / EasyClaw**：NullClaw 3 issue 0 PR（05-29 后无发版）、TinyClaw 全 0（03-26）、ZeptoClaw 1 issue 0 PR（04-07）、EasyClaw 纯发布流水线——**四者均可判定为事实性停更或仅维护发布**。
