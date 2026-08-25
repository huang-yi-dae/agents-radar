# OpenClaw 生态社区动态日报 2026-08-25

> 生成时间: 2026-08-25 02:30 (GMT+8) | 覆盖: OpenClaw + 12 个 peer 项目
> 数据来源: `gh api` 近 24h 原始抓取（窗口自 2026-08-24T00:00:00Z 起），未调用任何 LLM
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

# OpenClaw 跨生态对比分析报告（2026-08-25）

## 1. 生态全景

今日是 OpenClaw 生态的**「集中发版日」**——OpenClaw 本体（v2026.8.1-beta.3，08-24）、CoPaw（v2.1.1-beta.3，08-25）、NanoClaw（v2.3.0，08-24）、LobsterAI（2026.8.25）、EasyClaw（v1.8.115，08-25）**五个项目在 24h 内释出新版本**。活跃度分布延续强烈两极：领跑的是 OpenClaw（39 PR）、NanoClaw（34 PR）、CoPaw（33 PR）、IronClaw（16 PR）、Zeroclaw（15 PR）；而 PicoClaw（0/0）、TinyClaw（0/0）、ZeptoClaw（1 issue/0 PR）、NullClaw（2 issue/0 PR）、EasyClaw（0/0）继续滑向事实性停更或纯发布流水线。

贯穿全场的隐性主线是 **「provider 契约漂移」成为共享痛点**：OpenClaw #129355「当前 main 的 Claude auth 契约漂移破坏仓库 CI」、NanoClaw #3533「fix(opencode)：保留 model/runtime 契约」、CoPaw #7277「刷新 Aliyun/Kimi 模型目录」——**每当上游模型/provider 改动，所有 wrapper 都要同步付税**。这与 CLI 侧 Skills 今日的安全/契约修复同频，确认整个赛道都在为「可信执行」补课。

## 2. 各项目活跃度对比（近 24h）

| 项目 | 活跃 Issues（新建） | PR（新建） | 最新 Release | 状态判断 |
|------|-------------------|-----------|-------------|---------|
| **OpenClaw** | 100+（9） | 39（39） | **v2026.8.1-beta.3（08-24）** | 高强度打磨 + 发版 |
| **NanoClaw** | 68（5） | **34（34）** | **v2.3.0（08-24）** | 发版 + provider 赶工 |
| **CoPaw** | 100+（22） | 33（33） | **v2.1.1-beta.3（08-25）** | 发版 + QwenPaw 验证 |
| **IronClaw** | 89（29） | 16（16） | ironclaw-v1.3.0（08-19） | WebUI v2 重构 |
| **Zeroclaw** | 100+（4） | 15（15） | v0.8.4（08-02） | 安全/网关推进 |
| Moltis | 24（1） | 7（7） | **20260824.01（08-24）** | 发版 + OAuth 补全 |
| NanoBot | 54（10） | 27（27） | v0.3.0（07-25） | WebUI/TUI 打磨 |
| LobsterAI | 25（1） | 16（16） | **2026.8.25** | 今日发版，UI 库打磨 |
| PicoClaw | 6（0） | 0（0） | nightly（07-02） | 静默 |
| NullClaw | 3（2） | 0（0） | v2026.5.29（05-29） | 半停更 |
| TinyClaw | 0（0） | 0（0） | v0.0.20（03-26） | 停更 |
| ZeptoClaw | 1（1） | 0（0） | v0.9.2（04-07） | 停更 |
| EasyClaw | 0（0） | 0（0） | **v1.8.115（08-25）** | 纯发布流水线 |

> 读表提示：OpenClaw / Zeroclaw / CoPaw 的 issue 触及 100 上限，故标注「新建」列。EasyClaw 今日发 v1.8.115 但 issue/PR 均为 0——**纯发布流水线，无公开协作痕迹**。

## 3. 共同关注的功能方向

- **「provider 契约漂移」成为跨仓共债**：OpenClaw #129355（Claude auth 契约漂移破坏 CI）、NanoClaw #3533（保留 opencode model/runtime 契约）、#3525（修复盲 agent-scope prompt + OneCLI credential 步骤）、CoPaw #7277（刷新 Aliyun/Kimi 模型目录）——模型/provider 侧每一次变更，wrapper 都要同步付税。**信任问题正从「模型够不够聪明」下沉到「契约是否仍成立」**。
- **安全/可信执行全面铺开**：OpenClaw #129316「gateway 重启恢复状态权威化」、#129355（同上契约）、Zeroclaw #10337「git 操作遵守 allowed roots」、NanoBot #5536「受限 shell 缺少 sandbox 时 fail-closed」、Moltis #1244「Fix Fastmail MCP OAuth scope 注册」、#1240「xAI Grok 订阅 OAuth」——**把「谁能动什么、凭证如何安全」做成一等公民**，与 CLI 侧 Skills 的安全 PR 互为镜像。
- **内存/状态边界继续收敛**：OpenClaw #20695「Memory Megathread」仍以 162👍/137💬 居该仓历史第一热帖；Moltis #1236「限定本地 embedding 编码批次」、CoPaw #7296「OpenAI Responses 多轮 400」——**记忆/状态的可控性是全赛道未完工的地基**。
- **持久会话/PTY 架构升温**：OpenClaw #129120「拒绝空 sessions_search 查询」、NanoBot #5537「跨 turn 持久化会话焦点」、CoPaw #7294「opt-in 图片按像素限制缩放」——各家把「会话/媒体状态可控」当体验分水岭。

## 4. 差异化定位

- **OpenClaw（本体）**：beta.3 之后的重心是「可靠性修复」。新 PR 全是底层加固：#129374「隔离原生 CLI 可用性解析」、#129363「无 handler 时 perf(extensions) 跳过 emit()」、#128886「code-mode 在后台 shell sessionId 上死等」修复、#129365「流式回复不再为事件构建 extension context」、#129316「gateway 重启恢复状态权威化」。新 issue #129355「Claude auth 契约漂移破坏 CI」是今日最实的痛点。定位仍是**最完整的多端 Agent 操作系统**，但「消息/工具可靠性 + 上游契约」是其长期债。
- **NanoClaw**：v2.3.0（34 PR 载入）方向是「多端接入 + 驱动赶工」——#3533 修复 opencode model/runtime 契约、#3525 修复盲 agent-scope prompt + OneCLI credential、#3523 合并 main 到 providers、#3507 加 Mattermost 安装 skill、#3532「add-* 工具按 agent 作用域漏掉后建 agent」。issue #3535「add-vercel 每会话 skill 拷贝阻塞 spawn 时符号链接同步」暴露快速扩张下的脚手架债。定位是**provider 广度驱动的快速扩张派**。
- **CoPaw**：今日发 v2.1.1-beta.3（33 PR），问题密度同步高——#7296「OpenAI Responses 多轮 400 'Referenced reasoning'」、#7295「QwenPaw v2.1.1-beta.3 安装验证」、#7262「侧边菜单无响应」。PR #7294「opt-in 图片按像素限制缩放」、#7293「CI 测试拆三并行分片」、#7292「+19 单测文件提 5.02pp 覆盖」。定位偏向**中文社区 Qwen 系多 Agent 工作台**，扩张快、稳定性债同步累积。
- **IronClaw**：v1.3.0（08-19）之后进入 WebUI v2 重构节奏——#7884「用墙钟占用解锁卡死线程 + 诚实的 queued-busy 文案」、#7846「退役遗留审批回退」、#7883「通知中心加载时显示 loading shell」、#7881「用共享 Panel 替换遗留 Extensions 面板」。issue #7880/#7879 是对应 UI 迁移。定位是**NEAR/产品反馈驱动的成熟分支**，把「上手即崩」当头号 bug。
- **Zeroclaw**：15 个新 PR，集中在「运行时/工具安全」——#10337「git 操作遵守 allowed roots」、#10354「在 status 暴露 shell profile」、#10351「执行树迭代预算强制」、#10348「Windows 测试在 PR 上测受影响范围」、#10335「将 root schemars 置于 schema-export 之后」。定位是**最重「运行时不变量与预算」的 Claw 分支**。
- **Moltis**：20260824.01 之后 7 个 PR 全是边界/OAuth 补全——#1244 Fastmail MCP OAuth scope、#1240 xAI Grok 订阅 OAuth、#1237 Apple container 标识符 64 字符、#1238 共享 Slack 频道配置工具、#1243 限定 Apple container 标识符。issue #1239「加 xAI Grok 订阅 OAuth」同日被实现。定位是**小而稳的「边界克制」派**。
- **NanoBot**：v0.3.0（07-25）之后纯 PR 驱动——#5537 跨 turn 持久化会话焦点、#5536 受限 shell fail-closed、#5535 gateway 在 turn 前重试 MCP 就绪、#5534 skill 引用自动补全、#5531 后台 subagent 仅 turn 退出时等待。定位是**HKUDS 学术系多 Agent 工作台**，偏可观测性与接入广度。
- **LobsterAI**：今日发 2026.8.25（16 PR），全是 UI/库打磨——#2535「plan model catalog」、#2533「区分网页与本地服务的预览展示」、#2532「淡出登录引导 tip」、#2531「修复本地产物后台刷新闪烁」、#2529「完善资料库埋点与发布转化归因」。网易有道系，节奏稳但声量低。
- **PicoClaw / NullClaw / TinyClaw / ZeptoClaw / EasyClaw**：PicoClaw 0 活动（nightly 07-02）；NullClaw 2 issue 0 PR（05-29 后无发版）；TinyClaw 全 0（03-26）；ZeptoClaw 1 issue（REPL UX 硬化）；EasyClaw 今日发 v1.8.115 但 0 issue/PR——**五者均可判定为事实性停更或仅维护发布**。
