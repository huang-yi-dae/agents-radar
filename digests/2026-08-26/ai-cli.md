# AI CLI 工具社区动态日报 2026-08-26

> 生成时间: 2026-08-26 02:30 (GMT+8) | 覆盖工具: 7 个 CLI + Claude Code Skills
> 数据来源: `gh api` 近 24h 原始抓取（窗口自 2026-08-25T00:00:00Z 起），未调用任何 LLM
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

# AI CLI 工具社区动态横向对比分析报告（2026-08-26）

## 1. 生态全景

今日延续「发版日更档」与「冻结档」的断层，且剪刀差继续拉大：

- **今日发版档**：Claude Code **v2.1.245**、Codex **rust-v0.150.0-alpha.9**（及 alpha.8）、Gemini CLI **v0.58.0-preview.0** + nightly、OpenCode **v1.18.23**、Qwen Code **nightly.20260825**、EasyClaw **v1.8.115**、LobsterAI **2026.8.25**、CoPaw **v2.1.1-beta.3**、NanoClaw **v2.3.0**、Moltis **20260824.01** ——活跃项目把「日更」做成了默认节奏。
- **冻结档**：Copilot CLI 停在 **v1.0.81-9（08-14，已 12 天）**、Kimi 停在 **1.49.0（07-16，已 41 天）**、PicoClaw nightly（07-02）、TinyClaw v0.0.20（03-26）、NullClaw v2026.5.29（05-29）、ZeptoClaw v0.9.2（04-07）——沉默已从偶发变成结构性。

**PR 工厂**分层固化加剧：OpenClaw 今日 **58 PR**、OpenCode **49**、Qwen **36**、NanoClaw **26**、Codex **25**、CoPaw **24**。Claude Code 仍 0 PR（仓库不开放外部 PR），但 35 个新建 issue 中有 2 个是 **native build 2.1.243 在 glibc 2.44 下 segfault** 的回归（#89369 / #89427）——符号 interposition 导致 interposed free()/malloc 崩溃，属于发布质量信号，建议暂避 2.1.243 native build 或回退。

安全治理继续从「纸面承诺」下沉到「执行层可信」：Skills 新增 **HOL Guard 安全 skill** 与综合安全修复；Zeroclaw 修 git allowed roots、AuditLogger hash-chain 竞态投毒；OpenClaw 给 JSON 嵌套深度上界（防 native stack overflow）、llama-cpp 安全解压；NanoClaw 等 MCP 启动等待。

## 2. 各工具活跃度对比（近 24h）

| 工具 | 新建 Issue | 新建 PR | 近期 Release |
|------|-----------|---------|--------------|
| Claude Code | 35 | 0 | **v2.1.245（08-25）** |
| OpenAI Codex | 25 | 25 | **rust-v0.150.0-alpha.9（08-25）**、alpha.8 |
| Gemini CLI | 0 | 1 | **v0.58.0-preview.0（08-25）** + nightly |
| GitHub Copilot CLI | 8 | 0 | v1.0.81-9（08-14，**12 天未发新版**） |
| Kimi Code CLI | 0 | 0 | 1.49.0（07-16，**41 天**） |
| OpenCode | 22 | 49 | **v1.18.23（08-25）** |
| Qwen Code | 11 | 36 | nightly.20260825 |
| Claude Code Skills | 0 | 4 | — |

## 3. 重点动态

### Claude Code（v2.1.245）
- 发版 **v2.1.245**（08-25）。但 35 个新建 issue 中 2 个是高赞回归：**native build 2.1.243 在 glibc 2.44 segfault**（#89369 ⭐13 / #89427 ⭐11），interposed free()/malloc 符号冲突导致启动即崩。
- 其他：桌面端 split view 下 bash 代码块 Run 按钮消失、claude-vscode 新 channel MCP 连接失败、/exit 误列 session 而非终止。

### OpenAI Codex（rust-v0.150.0-alpha.9）
- alpha.9（08-25）+ alpha.8。25 PR：turn trigger metadata、worktree settings parser、content item kinds 默认开启、rollout migration 顺序修正。
- 25 issue：Windows localhost sidebar 渲染器高 CPU、Desktop 完成响应后反复登出、用户怒斥「Stop probing relays! 我付了 ¥1,400/月 Pro 三年」、MCP `input_required` 2026-07-28 规范 conformance 失败。

### Gemini CLI（v0.58.0-preview.0）
- preview.0（08-25）+ nightly。仅 1 PR（changelog）。静默日。

### GitHub Copilot CLI（v1.0.81-9，冻结 12 天）
- 8 issue、0 PR。MCP 启动仅连 3/18 server 且不重试、BYOK 下 MCP 图片静默丢弃、parent dir 权限 nag、粘贴 bug。冻结期用户抱怨持续堆积。

### Kimi Code CLI（1.49.0，冻结 41 天）
- 0 新建 issue/PR。完全静默。

### OpenCode（v1.18.23）
- 49 PR 洪流。**Rust rewrite**（#44816，6💬）继续推进；session message search、office/PDF 文档预览、persistent terminal panes 精炼、Bedrock 超大 event-stream frame 拒绝。
- 22 issue：Ox Alpha Free 因 OpenCode 并发过高报 Endpoint unavailable（#44850）、muse-spark-1.2-contributor 挂起/拒 753-tool 请求、Gemini Zen 重复 prompt 零缓存 token。

### Qwen Code（nightly.20260825）
- 36 PR。**standalone sessions for projectless tasks**（#9978，20💬）全场最热；trust generated-scripts root（#9987，16💬）；web-shell session token usage panel、persist reasoning effort、compact view only。
- 11 issue：DeepSeek vision 模型（deepseek-v4-flash-vision-exp）丢弃 image_url、v0.22.1 发布失败、release workflow 迁 ECS runner。

### Claude Code Skills（anthropics/skills）
- 4 PR：**HOL Guard 安全 skill**（#1648）、综合稳定性/校验/安全/文档修复（#1649）、pdf pypdf `get_form_fields()` 迁移、CoolProp Skill。

## 4. 小结
日更档与冻结档的剪刀差继续扩大；PR 贡献向 OpenCode / Qwen / OpenClaw 集中；Claude Code 的 native build segfault 是今日最该警惕的质量回退；安全治理能力持续从纸面下沉到执行层。
