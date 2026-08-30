# OpenClaw 生态社区动态日报（2026-08-30）

> 生成时间：2026-08-30 02:30 CST ｜ 数据窗口：2026-08-29 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。

## 今日总览

OpenClaw 生态今日主线是 **「会话性能 / 上下文压缩 / 安全边界」**：OpenClaw 自身 #123535「避免 session catalog 刷新风暴」以 167💬 成为全场互动最高 PR；跨仓「安全边界」共识继续强化——OpenClaw #116489「install policy 警告需显式确认」、#120900「复核 install policy 警告」、#132374「把电脑控制绑定到 session 桌面」；Zeroclaw #10142「zerorelay 盲中继 + 原生 mTLS」安全传输；NanoBot #5536「受限 shell 无沙箱时 fail-closed」。周边项目在两条线分化：**长期记忆/持久化**（CoPaw #7080 PowerContext 可插拔长期记忆、NanoClaw #3653「durable host」协调状态）与**边缘/多租户基座**（Zeroclaw Hailo-Ollama 原生推理、CoPaw QwenPaw Hub 多租户）。NullClaw / TinyClaw / ZeptoClaw / EasyClaw / Moltis 持续静默或低活。

## 旗舰与核心 peers 动态对比

| 项目 | 最新版本（窗口内） | 窗口活跃 Issue | 窗口活跃 PR | 焦点 |
|------|-------------------|---------------|------------|------|
| OpenClaw | v2026.9.1-beta.1 (08-28) | 100 | 34 | 会话 UX / 压缩 / 安全边界 |
| Zeroclaw | v0.8.4 (08-02) | 100 | 14 | Hailo-Ollama / token 计费 / mTLS |
| NanoClaw | v2.3.0 (08-24) | 54 | 24 | 语音转录 / durable host / OAuth |
| IronClaw | ironclaw-v1.4.0 (08-27) | 11 | 4 | 压缩边界 / 生命周期 hook |
| CoPaw | v2.2.0-beta.3 (08-28) | 18 | 2 | QwenPaw Hub 多租户 / 长期记忆 |
| NanoBot | v0.3.0 (07-25) | 17 | 10 | WebUI 通知 / 沙箱 fail-closed |
| PicoClaw | nightly (07-02) | 6 | 1 | QQ 附件 / 私聊话题 |
| LobsterAI | 2026.8.28 | 6 | 0 | 中文社区（多 stale） |
| NullClaw / TinyClaw / ZeptoClaw / EasyClaw / Moltis | — | 0 | 0 | 🔴 静默 |

## 各项目详情

### OpenClaw（openclaw/openclaw）
- 最新 v2026.9.1-beta.1（08-28），34 PR。高互动：
  - #123535「fix(ui): 避免 session catalog 刷新风暴」💬167（已合并）—— 性能/可用性。
  - #69822「feat(session-message-events) socket.drain」⭐3 💬59 —— 消息投递可靠性。
  - #130993「fix: Responses sessions 在触达上下文上限前压缩」💬54（**open, P1**）—— 上下文管理。
  - #116489「feat(security): install policy 警告需显式确认」⭐1 💬49（security-boundary）。
  - #128995「feat: 从 chat header 提供完整 session 操作」💬49。
  - #123975「fix(scripts): 超时/信号时清理 tsgo 进程树」💬47。
  - #120900「feat(ui): 复核 install policy 警告」⭐1 💬44（security-boundary）。
  - #132454「feat(ui): 按账户展示 provider 用量」💬43。
  - #132908「fix(codex): 支持 Codex 0.151.0 的分页 message forks」—— 正好衔接今日 Codex 稳定版。
  - #132374「fix(cloud): 把电脑控制绑定到 session 桌面」（security-boundary / merge-risk）。

### Zeroclaw（zeroclaw-labs/zeroclaw）
- 最新 v0.8.4（08-02），14 PR，互动密度极高：
  - #9109「feat(providers): 原生 Hailo-Ollama 支持」💬64 —— 边缘 AI 推理。
  - #9713「feat(runtime): 在 history-trim 事件上暴露 token 计费」💬58。
  - #10142「feat(zerorelay): 盲中继 + 原生 mTLS 注册实现安全传输」💬47（**domain:security**）。
  - #9819「fix(multimodal): 像素级图像校验防止损坏图」💬45。
  - #9535「feat(runtime): 把上下文压缩锚定到模型窗口比例」💬41。
  - #9447「fix(anthropic): 分类不完整的终端响应」💬40；#9420「支持存储的 OAuth profiles」💬35；#9740「VoiceHost WebSocket 桥接」💬30。

### IronClaw（nearai/ironclaw）
- 最新 ironclaw-v1.4.0（08-27），4 PR。#7978「fix(compaction): 约束累积 summarizer 输入」💬12；#7824「Context projection：Pi 式压缩屏障 + 结构化摘要」💬5；#7770「Epic: hook agent 生命周期（after-turn / before-turn / compaction / tool-res）」💬4；#7961「scoped tenant BI 遥测」；#7899「发布自动化运行前失败」；#7977「主导重复输出时终止并限制交互墙钟」。

### CoPaw（agentscope-ai/CoPaw）
- 最新 v2.2.0-beta.3（08-28），18 活跃 / 2 PR。多租户 + 长期记忆是 2.2.0 主题：
  - #7318「[Discussion] QwenPaw Hub 多租户版即将在 2.2.0 到来」💬14。
  - #7080「[Feature] 可选 PowerContext 可插拔长期记忆后端」💬14（**Under Review**）。
  - #6770「让 Chrome tab 生命周期跨响应周期可配置」；#7301「MCP 旧迁移遗留空 env 客户端 dangling 凭证」；#6874「MCP 可配置工具调用超时」。
  - 讨论项：#7405 Plan Mode、#7406 官方主题、#7398「/btw 侧问命令（像 Claude Code）」。

### NanoClaw（qwibitai/nanoclaw）
- 最新 v2.3.0（08-24），24 PR。**长期记忆/持久化方向**：
  - #3653「rollup: the durable host —— 协调状态、唤醒缝、reconcile 队列、重启」（core-team，长期记忆基石）。
  - #2361「[codex] 收紧 codex provider 契约」⭐1 💬3；#1102「credential-proxy 自动刷新 OAuth、处理仅 keychain 鉴权」；
  - #3645「bash nanoclaw.sh 无限挂起无日志」；#3646「host-sweep 30 分钟回合上限可配置」；#3654「onecli 为 host.docker.internal 加 NO_PROXY 让 host 侧 MCP 可达」；#2954「docs(security): 加报告与分流策略」。

### NanoBot（HKUDS/nanobot）
- 最新 v0.3.0（07-25），10 PR。#5602「WebUI 完成通知音」；#5600「取消时关闭原生 reasoning」；#5596「在线发现 OAuth 模型目录」；#5536「**fix(exec): 受限 shell 缺沙箱时 fail-closed**」（security, p1）；#5405「skills 支持仅手动调用」；#5568「让 runner 拥有上下文压缩」。

### 其余
- **PicoClaw**：#3315「私聊 bot 支持话题」💬6；#1349「QQ 附件解析回复」💬5。
- **LobsterAI**：中文社区向，#1138/#1142/#1143/#1144/#1145 多为 stale 的 feat/bug（技能快捷创建、图标保存、定时任务状态）—— 社区活跃但合并停滞。
- **NullClaw / TinyClaw / ZeptoClaw / EasyClaw / Moltis**：窗口内 0 活动，持续静默。

## 跨生态对比

| 维度 | OpenClaw（中心） | Zeroclaw（边缘/性能） | IronClaw + CoPaw（企业化） | NanoClaw + NanoBot（能力补全） |
|------|----------------|---------------------|--------------------------|------------------------------|
| 当前重心 | 会话 UX + 压缩 + 安全边界 | 边缘推理 + 计费 + 安全传输 | 多租户 + 长期记忆 + 生命周期 | durable host + 沙箱 fail-closed |
| 发版节奏 | 周更 beta | 月度稳定 + 高频 PR | IronClaw 周更 / CoPaw 日更 beta | 月度 |
| 社区语言 | 英文为主 | 英文 | CoPaw 中文社区强 | 中文 |

**观察**：OpenClaw 作为生态中心继续强化「安全边界」与「长上下文管理」；周边项目在两条线分化——Zeroclaw 往**边缘硬件 + 成本可观测 + 传输安全**下沉，IronClaw/CoPaw 往**多租户 + 长期记忆 + 生命周期 hook**上浮。今日 Zeroclaw #10142 的 mTLS 与 NanoBot #5536 的 fail-closed、OpenClaw 的 install policy 确认，三处独立项目同时收紧「agent 执行边界」，安全已成生态级共识。

## 横向观察
1. **安全边界生态级收敛**：install policy 确认（OpenClaw）+ mTLS 盲中继（Zeroclaw）+ 沙箱 fail-closed（NanoBot）三路并进。
2. **长期记忆从概念变模块**：CoPaw PowerContext、NanoClaw durable host、OpenClaw 压缩前移，均指向「agent 跨会话/跨重启保留状态」的可落地工程。
3. **压缩成共性功课**：OpenClaw #130993、Zeroclaw #9535、IronClaw #7978、NanoBot #5568 都在做上下文压缩——大模型上下文窗口的管理是 2026 年 agent 框架的共同考题。
