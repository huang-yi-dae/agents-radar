# OpenClaw 生态社区动态日报（2026-08-28）

> 生成时间：2026-08-28 09:52 CST ｜ 数据窗口：2026-08-27 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。

## 今日总览

OpenClaw 本体以 **61 PR / 11 issue** 维持旗舰级活跃度；CoPaw、IronClaw、Zeroclaw、NanoClaw 次活跃（29–36 PR），形成「对话式 agent 运行时」活跃带；NullClaw / TinyClaw / ZeptoClaw / Moltis / EasyClaw / PicoClaw 基本静默。本日报首次纳入 DeepSeek Harness（计入 CLI 篇），此处生态口径仍为 OpenClaw + 12 peers。

## OpenClaw 本体（openclaw/openclaw）

- **发版**：v2026.8.1-beta.3（08-24）+ beta.2（08-15）预发布。
- **重点 PR**：
  - #128995 从聊天头部提供完整会话操作（49💬，最高讨论度）
  - #130993 Responses 会话在触及上下文上限前主动压缩
  - #130989 Slack：通过带字幕的媒体上传投递 TTS 语音笔记
  - #130962 备份：在 sqlite 快照前释放审计 lease
  - #131267 iOS：一步完成 QR 配对
- **重点 Issue（多为健壮性）**：
  - #131340 [Bug] Code Mode 变更恢复缺少规范的效果来源契约
  - #131323 Git checkout 进度淹没 worktree 创建错误
  - #131303 自动会话标题把文件请求当成命名
  - #131374 静默 cron 心跳在瞬时基会话无持久性时失败

## Peers 动态

| Peer | 最新版（窗口/近） | 新 PR | 新 Issue | 亮点 |
|------|------------------|------|---------|------|
| NanoBot (HKUDS/nanobot) | v0.3.0 (07-25) | 26 | 2 | 可插拔 recall 后端、fallback 显式化、MCP 自动刷新 OAuth |
| Zeroclaw (zeroclaw-labs) | v0.8.4 (08-02) | 36 | 2 | Serply Web 搜索、持久会话提示附件、受控 delegate FS 工具 |
| NanoClaw (qwibitai) | v2.3.0 (08-24) | 29 | 9 | 实现 codex / opencode provider 契约、按 core 渲染 provider 指令 |
| IronClaw (nearai) | v1.4.0-rc.1 (08-27) | 32 | 30 | 持久用户 sandbox executor（12💬）、Gmail 语义输出 |
| CoPaw (agentscope-ai) | v2.2.0-beta.1 (08-27) | 34 | 16 | QwenPaw Hub 多租户版将至、token 用量 prompt cache 可观测 |
| LobsterAI (netease-youdao) | 2026.8.26 (08-27) | 9 | 2 | 模型折叠、安装器静默 banner、资料库缩略图修复 |
| PicoClaw (sipeed) | v0.3.1 (06-30) | 1 | 1 | 修复卡顿界面 |
| Moltis (moltis-org) | 20260827.01 (08-27) | 0 | 0 | 日更但无 PR |
| EasyClaw (gaoyangz77) | v1.8.117 (08-26) | 0 | 0 | 静默 |
| ZeptoClaw (qhkm) | v0.9.2 (04-07) | 0 | 0 | 静默 |
| NullClaw (nullclaw) | v2026.5.29 (05-29) | 0 | 0 | 静默 |
| TinyClaw (TinyAGI) | v0.0.20 (03-26) | 0 | 0 | 静默 |

## 跨生态横向观察

1. **中心地位稳固**：OpenClaw 61 PR 约为最活跃 peer（Zeroclaw 36）的 1.7 倍，仍是生态事实中心。
2. **活跃带补「企业/多租户」能力**：CoPaw 推 QwenPaw Hub 多租户、IronClaw 推持久用户 sandbox executor、NanoClaw 统一 codex/opencode provider 契约——对话式 agent 正从「个人玩具」走向「团队基座」。
3. **静默带边缘化风险**：NullClaw / TinyClaw / ZeptoClaw 已多周无提交，Moltis / EasyClaw 仅发版无 PR，若不恢复活跃度恐被生态淘汰。
