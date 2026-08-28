# AI CLI 工具社区动态日报（2026-08-28）

> 生成时间：2026-08-28 09:52 CST ｜ 数据窗口：2026-08-27 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> ⭐ 本期新成员：**DeepSeek Harness** 正式纳入 Agent CLI 信息来源。

## 今日总览

8 个 AI 编码 CLI 工具 + Claude Code Skills 近 24h 内普遍活跃：Claude Code、Codex、OpenCode、Qwen Code 维持日更/隔日更节奏，Copilot CLI 推进 1.0.82 预发布，DeepSeek Harness 首次入榜即见到 08-27 的新发版。值得警惕的是两类质量信号——Claude Code 的 glibc 2.44 SIGSEGV 回归仍未正式关闭，Copilot CLI 出现 13GB 日志膨胀的 TUI 冻结严重 bug。

## 工具动态对比表

| 工具 | 最新版本（窗口内） | 窗口内 Release | 新 Issue | 新 PR | 活跃度 |
|------|-------------------|---------------|---------|------|-------|
| Claude Code | v2.1.250 (08-28) | 2 | 16 | 0 | 🔥 高 |
| OpenAI Codex | rust-v0.151.0-alpha.7 (08-27) | 2 | 36 | 15 | 🔥 高 |
| GitHub Copilot CLI | v1.0.82-0 (08-27) | 2 | 25 | 0 | 🟠 中 |
| Kimi Code CLI | 1.49.0 (07-16) | 0 | 1 | 1 | 🔴 静默 |
| OpenCode | v1.18.23 (08-25) | 2 | 12 | 53 | 🔥 高 |
| Qwen Code | v0.22.2 (08-26) | 2 | 12 | 59 | 🔥 高 |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.1 (08-27) | 2 | 0 | 0 | 🟡 新接入 |
| Gemini CLI | v0.59.0-nightly (08-27) | 2 | 1 | 1 | 🟡 低 |

## 各工具详情

### Claude Code（anthropics/claude-code）
- **发版**：v2.1.250（08-28）+ v2.1.248（08-27）连续两版，节奏稳定。
- ⚠️ **质量回归未修复**：#89390「Claude Code 2.1.243 crashes with SIGSEGV on startup (null pointer dereference)」⭐12 仍 OPEN。这是此前 08-26 日报追踪的 glibc 2.44 段错误回归（同源 #89369 / #89427）的延续——官方至今未在 issue 中确认修复。
- 新增 #89648（Windows MSIX：orphaned Claude.exe helper 跨版本升级锁死可执行文件）、#90250（GPU process 自 v2.1.237 起反复 crash，v2.1.246 仍存在）。
- **结论**：Windows 用户基本无碍；Linux/Arch/WSL 且 glibc 2.44 环境仍建议锁定 2.1.241，升级前看清。

### OpenAI Codex（openai/codex）
- **发版**：rust-v0.151.0-alpha.7（08-27）+ alpha.6 连续预发布。
- **Windows / macOS 桌面痛点集中**：#40700（Codex Desktop 无法启动：bundled codex.exe 重定位失败）、#40968（Send 按钮转圈、prompt 永不提交）、#40815（macOS 反复登出，但 CLI/Web 正常）、#40782（macOS 26 全局 UI 文字变细变模糊）。
- PR 趋势：#41232 在环境上下文暴露 PowerShell 版本、#41227 为提权 Windows sandbox 命令选用兼容 PowerShell、#41219 重试远程注册冲突。

### GitHub Copilot CLI（github/copilot-cli）
- **发版**：v1.0.82-0（08-27 预发布）+ v1.0.81（08-26 稳定）。
- 🔴 **严重 bug**：#4612「Runaway FileWatch host-event loop freezes TUI and grows debug log to 13 GB」——文件监视事件循环失控，冻住 TUI 并把调试日志撑到 13GB。
- #4645 `session.resume` 静默忽略 `model` 参数；#4642 让 `--name` 创建或恢复会话；#4621 橡皮鸭审查无可验证记录。

### Kimi Code CLI（MoonshotAI/kimi-cli）
- 最新稳定版仍为 1.49.0（07-16），窗口内无新发版，相对静默（已 40+ 天未发版）。
- #2621 用户抱怨 Kimi API 收费（原话情绪化）；PR #2622 bump asyncssh 2.23.1 修 GHSA-2wxc-x7rj-hg8f 安全漏洞。

### OpenCode（anomalyco/opencode）
- **发版**：v1.18.23（08-25）+ v1.18.22 稳定。
- **53 PR 高活跃**：#44826 在 IME 合成期间保持编辑器 inert、#45780 通过 server 渲染本地 Markdown 图片、#45794 刷新 Kobalte/Solid primitives、#45450 session 移动后刷新 Console 模型。
- Issue #45802 在 hyprland（Linux WM）小屏 tile 下 bun 崩溃；#45803 误将 $5 推荐奖励应用到错误账户。

### Qwen Code（QwenLM/qwen-code）
- **发版**：v0.22.2（08-26）+ cua-driver-rs-v0.20.1（08-26）。
- **59 PR 全场最活跃**：#10098 将 permissions.allow 与工具注册解耦（tools.eager）、#10024 web-shell 通过托管分享 HTML artifacts、#10011 持久化 reasoning effort、#10119 review 将 Step 3A fan-out 生成为工作流脚本、#10036 将 release 流水线 Linux 作业路由到 ECS runner 池。

### DeepSeek Harness ⭐（deepseek-ai/deepseek-harness，CLI 名 `dsh`）
- **首次纳入日报**。MIT 许可、TypeScript monorepo，DeepSeek 官方开源的编码智能体运行时，定位对标 Claude Code / OpenCode。
- **窗口内发版**：dsh-v0.1.2-alpha.1（08-27 16:57）+ dsh-v0.1.1-rc.2（08-21）——开发活跃。
- ⚠️ 该仓库**已关闭 GitHub Issues、改用 Discussions**，故 issues/PRs 抓取为 0；动态主要体现在 releases。真正社区热度会出现在 Trending / HN 两篇里。

### Gemini CLI（google-gemini/gemini-cli）
- **发版**：v0.59.0-nightly（08-27 / 08-26）夜版。
- PR #29110 将 read_file 内容经 FileSystemService 路由；#29112 功能请求：启动时追加 system prompt（`--append-system-prompt` / 环境变量）。

## Claude Code Skills（anthropics/skills）
- 6 PR，偏安全与质量：#1681 skill-creator 支持直接执行 package_skill.py、#1680 新增 prompt-fieldtest skill、#1678 在 run_eval.py 中对 skill_name 做路径穿越消毒、#1677 / #1676 mcp-builder 支持 streamable_http_client 并指定 utf-8 编码。

## 横向观察
1. **发版节奏两极**：Claude Code / Codex / Qwen / OpenCode 日更或两日更；Kimi 已静默 40+ 天、Copilot CLI 卡在 1.0.81→82 小幅推进。
2. **跨平台质量是共性短板**：Codex（Windows 桌面启动失败）、Claude Code（Windows GPU crash / MSIX helper 锁死）、Copilot CLI（13GB 日志膨胀）均暴露桌面端稳定性问题。
3. **国产 CLI 阵容扩张**：加入 DeepSeek Harness 后，Kimi / OpenCode / Qwen / DeepSeek 已占 8 个工具中的 4 席，国产编码智能体生态成形。
