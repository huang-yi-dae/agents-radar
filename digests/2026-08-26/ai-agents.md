# OpenClaw 生态社区动态日报 2026-08-26

> 生成时间: 2026-08-26 02:30 (GMT+8) | 覆盖: OpenClaw + 12 个 peers + Claude Code Skills
> 数据来源: `gh api` 近 24h 原始抓取（窗口自 2026-08-25T00:00:00Z 起），未调用任何 LLM
> 本日报由 agents-radar 本地自动化生成，所有摘要/对比/撰写均由执行代理人工完成，未调用任何外部大模型 API。

- [OpenClaw](https://github.com/openclaw/openclaw)
- Peers: [NanoBot](https://github.com/HKUDS/nanobot) · [Zeroclaw](https://github.com/zeroclaw-labs/zeroclaw) · [PicoClaw](https://github.com/sipeed/picoclaw) · [NanoClaw](https://github.com/qwibitai/nanoclaw) · [NullClaw](https://github.com/nullclaw/nullclaw) · [IronClaw](https://github.com/nearai/ironclaw) · [LobsterAI](https://github.com/netease-youdao/LobsterAI) · [TinyClaw](https://github.com/TinyAGI/tinyclaw) · [CoPaw](https://github.com/agentscope-ai/CoPaw) · [Moltis](https://github.com/moltis-org/moltis) · [ZeptoClaw](https://github.com/qhkm/zeptoclaw) · [EasyClaw](https://github.com/gaoyangz77/easyclaw)

---

## 生态概览

# OpenClaw 生态日报与跨生态对比（2026-08-26）

## 1. 今日主信号

- **OpenClaw 自身是 PR 发动机**：58 个新建 PR（全场最高），仅 3 个新建 issue。发版 **v2026.8.1-beta.3**（08-24）。重点 PR 聚焦「可信与稳定」：native availability 绑定 runtime authority、提前披露 exec retention-loss、JSON 嵌套深度上界（防 native stack overflow）、llama-cpp 安全解压、release live backends 发布 prepared runtimes。
- **跨生态出现共同架构方向：「家庭边缘网格 / 可选边缘 worker + 签名回执」**。该 RFC 在 **NullClaw**（RuntimeAdapter workers + signed receipts）、**IronClaw**（RFC remote edge workers）、**NanoClaw**（隔离容器作可选家庭边缘 worker）、**Zeroclaw**（pull workers + signed receipts 边缘网格）四仓同时浮现——本地/边缘算力联邦正在成为生态级共识。
- **发版活跃 vs 冻结依旧分化**：今日发版 LobsterAI 2026.8.25、CoPaw v2.1.1-beta.3、NanoClaw v2.3.0、Moltis 20260824.01、EasyClaw v1.8.115；冻结依旧是 TinyClaw（03-26）、ZeptoClaw（04-07）、NullClaw（05-29）、PicoClaw（nightly 07-02）。

## 2. 各项目活跃度对比（近 24h）

| 项目 | 新建 Issue | 新建 PR | 近期 Release |
|------|-----------|---------|--------------|
| OpenClaw | 3 | 58 | **v2026.8.1-beta.3（08-24）** |
| NanoBot | 3 | 18 | v0.3.0（07-25） |
| Zeroclaw | 5 | 13 | v0.8.4（08-02） |
| PicoClaw | 1 | 0 | nightly（07-02） |
| NanoClaw | 4 | 26 | **v2.3.0（08-24）** |
| NullClaw | 1 | 0 | v2026.5.29（05-29） |
| IronClaw | 25 | 8 | ironclaw-v1.3.0（08-19） |
| LobsterAI | 1 | 7 | **2026.8.25（08-25）** |
| TinyClaw | 0 | 0 | v0.0.20（03-26） |
| CoPaw | 20 | 24 | **v2.1.1-beta.3（08-25）** |
| Moltis | 0 | 2 | 20260824.01（08-24） |
| ZeptoClaw | 0 | 0 | v0.9.2（04-07） |
| EasyClaw | 0 | 0 | v1.8.115（08-25） |

## 3. 重点动态

### OpenClaw（v2026.8.1-beta.3）
- 58 PR。「可信」主题突出：`fix(auth)` native availability 绑定 runtime authority、`fix(agents)` 提前披露 exec retention-loss、JSON 嵌套深度上界防 stack overflow、`fix(llama-cpp)` 安全解压托管发布归档、`fix(config)` release live backends 发布 prepared runtimes。
- 3 issue：Compaction 摘要把原始 thinking block 喂给 provider（Anthropic 相关）、Codex Computer Use 在托管市场源升级后失效。

### NanoClaw（v2.3.0）
- 26 PR。`fix` agent-scope prompt、compose 把每个指令源内联成单一项目文档、等配置的 MCP 启动、codex refactor 保留 spec 丢弃重复 composer、runner lease-id claimants + restart-overlap 保护 + session claims fence。

### CoPaw（v2.1.1-beta.3）
- 24 PR + 20 issue。integration 覆盖扩展、console 任务结束未读指示、token-usage 从 colon key 恢复 legacy 模型名。Bug：Tauri 包携带 OpenSSL 3.0.x TLS 栈、QQ 对话重启丢失记忆、OpenAI Responses 多轮 400。

### Zeroclaw（v0.8.4）
- 13 PR + 5 issue。**安全修复密集**：git 操作遵守 allowed roots、AuditLogger hash-chain 在写入前推进状态（投毒 bug）、工具错误路径丢弃详细错误体、CodeQL ci 对齐 v4。另加 Mattermost 审批提示、runtime 暴露 shell profile。

### NanoBot（v0.3.0）
- 18 PR。加 AnySearch 作为 web 搜索 provider（key-可选匿名配额）、稳定 Codex prompt cache 路由、telegram 流式预览与消息归属、gateway 事件循环响应式。

### IronClaw（ironclaw-v1.3.0）
- 25 issue + 8 PR。device-link 引导恢复、webui 本地化与 Notification Center loading shell、agent-loop deferred tool 从未调用（123s 运行 bug）、RFC 远程边缘 worker、WS3b reskin 前的 app.css 兼容层退役。

### LobsterAI（2026.8.25）
- 7 PR。plan model catalog、artifacts 区分网页与本地服务预览、sidebar 登录促销淡出、library 本地产物后台刷新闪烁修复。

### Moltis（20260824.01）
- 2 PR。Fastmail MCP OAuth scope 注册、Brave 搜索参数校验。

## 4. 跨生态共同信号

**家庭边缘网格（household edge mesh / opt-in edge workers）** 是今日最值得记录的跨仓共识：NullClaw、IronClaw、NanoClaw、Zeroclaw 四仓各自提出或实现了「用 RuntimeAdapter/隔离容器作为可选家庭边缘 worker + 签名回执」的方向。这暗示 OpenClaw 生态正在从「单体 agent 运行时」向「可联邦的本地算力网格」演进——与中心化云推理形成对照，也契合隐私与离线优先的叙事。

**Codex 跨源联动**：OpenClaw 的「Codex Computer Use 升级后失效」issue 与 HN 的「OpenAI 恢复 Plus 用户 Codex 5 小时限额」相互映照，Codex 桌面/计算机使用仍是生态关注焦点。
