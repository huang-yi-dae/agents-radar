# OpenClaw 生态社区动态日报（2026-08-29）

> 生成时间：2026-08-29 09:43 CST ｜ 数据窗口：2026-08-28 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。

## 今日总览

OpenClaw 生态今日以 **「安全加固 + 会话 UX + 长期记忆/沙箱」** 为主线：OpenClaw 自身发 v2026.9.1-beta.1，75 个 PR 中安全类（install policy 确认、Responses 会话压缩）与 Web UI 会话操作占主导；Zeroclaw 以 87 PR 的体量领跑 peers，集中在 Hailo-Ollama 原生推理、token 计费、mTLS 中继；IronClaw 发 v1.4.0 并推进「持久用户沙箱 executor」；CoPaw 推 QwenPaw Hub 多租户与 PowerContext 可插拔长期记忆。整体呈现从「个人玩具」走向「团队/多租户基座」的企业化趋势。NullClaw / TinyClaw / ZeptoClaw 持续静默，PicoClaw 仅 3 条活动。

## 旗舰与核心 peers 动态对比

| 项目 | 最新版本（窗口内） | 新 Issue | 新 PR | 焦点 |
|------|-------------------|---------|------|------|
| OpenClaw | v2026.9.1-beta.1 (08-28) | 25 | 75 | 安全确认 / 会话 UX / 压缩 |
| Zeroclaw | v0.8.4 (08-02) | 13 | 87 | Hailo-Ollama / token 计费 / mTLS |
| NanoClaw | v2.3.0 (08-24) | 2 | 76 | 语音转录 V2 / 安全修复 |
| IronClaw | ironclaw-v1.4.0 (08-27) | 11 | 30 | 持久用户沙箱 / 压缩边界 |
| CoPaw | v2.2.0-beta.3 (08-28) | 57 | 43 | QwenPaw Hub 多租户 / 长期记忆 |
| NanoBot | v0.3.0 (07-25) | 7 | 23 | WebUI MCP Apps / 会话持久化 |
| PicoClaw | nightly (07-02) | 1 | 2 | QQ 附件解析 |
| LobsterAI | 2026.8.28 | 5 | 12 | 中文社区 / 稳定性 |
| Moltis | 20260827.01 | 1 | 0 | 沙箱 |
| EasyClaw | v1.8.118 (08-28) | 0 | 0 | 静默发版 |
| NullClaw / TinyClaw / ZeptoClaw | — | 0 | 0 | 🔴 静默 |

## 各项目详情

### OpenClaw（openclaw/openclaw）
- **发版**：v2026.9.1-beta.1（08-28）+ v2026.8.1-beta.3（08-24）。
- **75 PR**，高互动集中在：
  - #123535「fix(ui): 避免 session catalog 刷新风暴」💬167（已合并）—— 性能/可用性。
  - #116489「feat(security): install policy 警告需显式确认」💬49（security-boundary）。
  - #128995「feat: 从 chat header 提供完整 session 操作」💬49。
  - #130993「fix: Responses sessions 在触达上下文上限前压缩」💬46（**open, P1**）—— 上下文管理。
  - #120900「feat(ui): 复核 install policy 警告」💬44（security-boundary）。

### Zeroclaw（zeroclaw-labs/zerocaw）
- 最新 v0.8.4（08-02），但 **87 PR 全场最活跃**：
  - #9109「feat(providers): 原生 Hailo-Ollama 支持」💬61 —— 边缘 AI 推理。
  - #9713「feat(runtime): 在 history-trim 事件上暴露 token 计费」💬52。
  - #10142「feat(zerorelay): 用盲中继 + 原生 mTLS 注册实现安全传输」💬44。
  - #8561「feat(channels/telegram): 多消息流式模式」💬41。
  - #9535「feat(runtime): 将上下文压缩锚定到模型窗口比例」💬37。

### IronClaw（nearai/ironclaw）
- **发版**：ironclaw-v1.4.0（08-27）+ rc.1。
- 41 条活动；#7908「feat(loop): 在持久用户沙箱里 spike canonical executor」💬14 —— **持久沙箱**方向；#7978「fix(compaction): 约束累积 summarizer 输入」💬11；#7891「extensions 未投影的 capability payload + 盲目 24KiB head-slice 耗时 14.3s」性能问题。

### CoPaw（agentscope-ai/CoPaw）
- **发版**：v2.2.0-beta.3（08-28）。
- 57 issue / 43 PR。**多租户 + 长期记忆**是 2.2.0 主题：
  - #7318「[Discussion] QwenPaw Hub 多租户版即将在 2.2.0 到来：该建什么？」💬12。
  - #7080「[Feature] 可选的 PowerContext 可插拔长期记忆后端」💬12。
  - #7298「桌面与 Docker 包携带 OpenSSL 3.0.x 时代 TLS 栈（Python 3.11），被运营商 DPI 干扰」bug。
  - #5992「per-session 模型覆盖」。

### NanoClaw（qwibitai/nanoclaw）
- 最新 v2.3.0（08-24），76 PR。#2003「feat(skill): 语音转录 V2 —— 容器侧、默认主权化（sovereign）」；#216「security: 修复经 /proc 与 Read 工具的 secret 净化绕过」（已合并）。

### NanoBot（HKUDS/nanobot）
- 最新 v0.3.0（07-25），23 PR。#4346「fix(providers): 将剥离后的图片标记为不可见而非泄漏路径」；#5560「feat(cli): 让 nanobot 成为默认 agent 命令」；#5251「Feature: 给 WebUI 增加 MCP Apps host 支持」。

### 其余
- **PicoClaw**：#1349「feat(qq): 支持解析并回复更多附件类型」（已合并）；#3342「Opt-in 的 after-turn 转向模式」。
- **LobsterAI**：中文社区向，#2489「快更新 v4pro」、#2536「微信群已满」；代码侧 #1153 修复 Gemini /v1 路径 URL 拼接。
- **Moltis**：#1246「节点加入后沙箱无法运行」。
- **EasyClaw**：v1.8.118 静默发版（TK Copilot），issues 已关。
- **NullClaw / TinyClaw / ZeptoClaw**：窗口内 0 活动，持续静默。

## 跨生态对比

| 维度 | OpenClaw（中心） | Zeroclaw（边缘/性能） | IronClaw + CoPaw（企业化） | NanoClaw + NanoBot（能力补全） |
|------|----------------|---------------------|--------------------------|------------------------------|
| 当前重心 | 安全 + 会话 UX | 边缘推理 + 计费 + 传输安全 | 多租户 + 长期记忆 + 持久沙箱 | 语音转录 + WebUI MCP |
| 发版节奏 | 周更 beta | 月度稳定 + 高频 PR | IronClaw 周更 / CoPaw 日更 beta | 月度 |
| 社区语言 | 英文为主 | 英文 | CoPaw 中文社区强 | 中文 |

**观察**：OpenClaw 作为生态中心继续强化「安全边界」与「长上下文管理」；周边项目则在两条线上分化——Zeroclaw 往**边缘硬件 + 成本可观测**下沉，IronClaw/CoPaw 往**多租户 + 长期记忆 + 持久沙箱**上浮。这与大鹅关注的「Agent 知识管理」「AGI 基础设施」高度相关：长期记忆与持久沙箱正成为 agent 可长期运行的两块基石。

## 横向观察
1. **安全成为生态共识**：OpenClaw 的 install policy 确认 + Zeroclaw 的 mTLS 中继 + NanoClaw 的 secret 净化，三处独立项目同时强化「agent 执行边界」。
2. **长期记忆 + 持久沙箱是下一战场**：CoPaw PowerContext、IronClaw 持久沙箱、Qwen workspace memory 三路并进，指向「agent 跨会话/跨重启保留状态」这一核心难题。
3. **国产/中文社区话语权上升**：CoPaw 中文讨论、LobsterAI 中文 issue、EasyClaw（TK Copilot）均在中文语境活跃。
