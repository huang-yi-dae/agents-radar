# AI CLI 工具社区动态日报（2026-08-29）

> 生成时间：2026-08-29 09:43 CST ｜ 数据窗口：2026-08-28 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> ⭐ 信息来源：8 个 AI 编码 CLI 工具 + Claude Code Skills（DeepSeek Harness 持续在榜）。

## 今日总览

8 个 AI 编码 CLI 工具 + Claude Code Skills 在近 24h 内保持高频活跃：Claude Code、Codex、OpenCode、Qwen Code 依旧日更；Codex 一口气连发 6 个 alpha（含今日 alpha.12）；Qwen Code v0.22.3 稳定版落地、夜版已追到 08-29。值得关注的是两类信号——**Windows 端稳定性仍是重灾区**（Claude Code 的「窗口置顶」issue 以 90👍 登顶、Codex Windows 桌面痛点集中），以及 **OpenCode 单库 issues/PRs 冲到 100 条且 `opencode.db` 膨胀到 13GB+** 的存储隐患。国产 CLI（Kimi / OpenCode / Qwen / DeepSeek）占 8 席中 4 席的格局不变。

## 工具动态对比表

| 工具 | 最新版本（窗口内） | 窗口内 Release | 新 Issue | 新 PR | 活跃度 |
|------|-------------------|---------------|---------|------|-------|
| Claude Code | v2.1.251 (08-28) | 2 | 100 | 0 | 🔥 高 |
| OpenAI Codex | rust-v0.151.0-alpha.12 (08-29) | 6 | 90 | 10 | 🔥 高 |
| GitHub Copilot CLI | v1.0.82-1 (08-27) | 2 | 25 | 0 | 🟠 中 |
| Kimi Code CLI | 1.49.0 (07-16) | 0 | 7 | 1 | 🔴 静默 |
| OpenCode | v1.18.25 (08-28) | 2 | 24 | 76 | 🔥 高 |
| Qwen Code | v0.22.3 (08-28) | 2 | 15 | 85 | 🔥 高 |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.1 (08-27) | 1 | 0 | 0 | 🟡 新接入 |
| Gemini CLI | v0.59.0-nightly (08-28) | 3 | 99 | 1 | 🟡 低 |

## 各工具详情

### Claude Code（anthropics/claude-code）
- **发版**：v2.1.251 + v2.1.250 连续两版（08-28），日更节奏稳定。
- 🔴 **Windows 端高关注 bug**：#85891「Claude Desktop (Windows 11) 主窗口始终置顶于其他应用之上」⭐90 💬41 成为窗口内互动最高 issue；#88093 为同类复现（⭐19）。#89680 / #89687 仍是 Windows MSIX 更新遗留孤儿进程、强制注册到存活 AppX 容器的问题。
- **权限问题**：#13340「global/local settings.json 的 allow 权限未被 Claude Code 尊重」⭐51 💬26（bug / area:permissions），是权限模型的老痛点。
- **结论**：Windows 桌面用户需留意置顶与更新残留；permissions.json 的 allow 规则仍可能不生效，配置时建议显式验证。

### OpenAI Codex（openai/codex）
- **发版**：rust-v0.151.0-alpha.12（08-29）+ alpha.8~11 连续预发布，节奏极快。
- **Windows / macOS 桌面痛点集中**：
  - #39903「增加选项关闭『Ran N commands』折叠、始终展示已执行命令」⭐64 💬42 —— 透明度诉求，互动最高。
  - #28919「Windows Codex App 的 Settings > Connections 缺少『控制其他设备』标签页」⭐49。
  - #37403「[macOS][回归] Desktop 无法恢复 Remote Control / CLI 线程：already has an active…」⭐32。
  - #33776「ChatGPT.exe 在 Windows 上派生数百个 taskkill.exe / conhost.exe」⭐27（性能）。
  - #38455「ChatGPT desktop 反复派生 Computer Use worker 并以 V8 OOM 崩溃」⭐16 💬39。

### GitHub Copilot CLI（github/copilot-cli）
- **发版**：v1.0.82-1（08-27 预发布）+ v1.0.81（08-26 稳定）。
- 窗口内 25 issue、0 PR，整体偏稳定推进。
- #4480「Atlassian MCP OAuth 在 1.0.82 失败：Incompatible authorization server (RFC 8414 §3.3)」⭐6 💬7（已 closed）；#1392「OmniSharp LSP 在大项目默认超时内无法完全加载」⭐5；#4612「Runaway FileWatch 事件循环冻住 TUI 并把调试日志撑到 13GB」仍在 open（💬7）；#4535「v1.0.81 预发布中 `store_memory` 报 Instance id is required 失败」。

### Kimi Code CLI（MoonshotAI/kimi-cli）
- 最新稳定版仍为 1.49.0（07-16），窗口内无新发版，相对静默（已 40+ 天未发版）。
- #2625「MCP 工具调用绕过内置 secret-file 防护（任意文件读演示）」—— 安全相关，值得重视；#2623「Plan 模式在 Bash echo / ReadFile 上无限循环而非写计划」。

### OpenCode（anomalyco/opencode）
- **发版**：v1.18.25 + v1.18.24（08-28）连续稳定版。
- **76 PR 高活跃**，重点 PR：
  - #34947「feat(opencode): 给 task tool 加 dispatch controls」⭐18 💬7。
  - #32425「feat(opencode): 中断正在运行的 subagent —— steer / cancel / abort」⭐7 💬5。
  - #40142「表面被截断的 turns 而非结束循环」、#42771「从 event payload 中驱逐 message diff patches」。
- ⚠️ **存储隐患**：#33356「`event` 表无界增长：opencode.db 达到 13GB+，多为 message.updated.*」⭐9 💬24（label 2.0）。长期运行需注意磁盘占用。
- 🇨🇳 **腾讯相关**：#45996「Console Go provider.only: tencent 让 mimo-v2.5 路由断裂」—— 国产模型接入的现实坑。

### Qwen Code（QwenLM/qwen-code）
- **发版**：v0.22.3（08-28 稳定）+ v0.22.3-nightly（08-29）。
- **85 PR 全场最活跃**，互动热度惊人（评论数远超其他工具）：
  - #9607「fix(core): 降级 balanced inline thinking blocks 而不是让 turn 失败」💬98。
  - #8332「feat(cli): attachments 的 audio bridge（语音桥接）」💬81。
  - #10036「fix(ci): 把 release 流水线 Linux 作业路由到 ECS runner 池」💬77。
  - #8583「feat(web-shell): 实验性 session workflow cockpit」💬47。
  - #9895「feat(daemon): 支持作用域化的 workspace memory 任务」💬43。
  - #9590「feat: provider-aware 的 reasoning 控制」💬39；#9739「feat(core): 将在 session shell 内经由 `gh pr create` 创建的 PR 绑定」。
- **结论**：Qwen Code 正从「编码 CLI」向「带语音桥接 + workspace 记忆 + 工作流驾驶舱」的平台演进。

### DeepSeek Harness ⭐（deepseek-ai/deepseek-harness，CLI 名 `dsh`）
- 持续在榜。MIT 许可、TypeScript monorepo，DeepSeek 官方开源编码智能体运行时，定位对标 Claude Code / OpenCode。
- 窗口内 Release：dsh-v0.1.2-alpha.1（08-27）仍为最近发版；该仓库已关 GitHub Issues 改用 Discussions，故 issues/PRs 抓取为 0，社区热度体现在 releases 与 Discussions。

### Gemini CLI（google-gemini/gemini-cli）
- **发版**：v0.59.0-nightly（08-28 / 08-27）+ v0.57.0 稳定（08-25）+ v0.58.0-preview.0。
- 99 issue、1 PR，集中在 agent 可靠性：#21409「Generalist agent 卡死」⭐8 💬8；#22323「Subagent 在 MAX_TURNS 后恢复被报成 GOAL success，掩盖中断」💬13；#21968「Gemini 不够用 skills 和 sub-agents」；#25166「Shell 命令执行完成后卡在『Waiting input』」。

## Claude Code Skills（anthropics/skills）
- 7 PR，整体偏**Windows 兼容与质量**：
  - #1687 / #1686「skill-creator 在 Windows 上对含非 ASCII 文本的 skill 崩溃，缺 utf-8 编码」。
  - #1685 / #1684「claude-api 的 SKIP provider grep 锚定防止误匹配（如 coherent）、压缩 frontmatter description 到 1024 字符限制内」。
  - #1681「skill-creator 支持直接执行 package_skill.py 并更新使用路径」。
  - #1683「mcp-builder 的 evaluation.py 文件写入指定 utf-8 编码」。

## 横向观察
1. **发版节奏两极**：Claude Code / Codex / Qwen / OpenCode 日更或两日更；Kimi 已静默 40+ 天、Copilot CLI 卡在 1.0.81→82 小幅推进。
2. **Windows 桌面是共性短板**：Claude Code（窗口置顶 + MSIX 残留）、Codex（控制设备标签页缺失 + 进程派生失控）、Copilot CLI（13GB 日志）均暴露桌面端稳定性问题——跨平台质量是 2026 年编码 agent 的共同考题。
3. **存储与记忆成新焦点**：OpenCode 的 `opencode.db` 13GB+、CoPaw / NanoClaw 的「长期记忆后端」、Qwen 的 workspace memory，都指向「agent 长期运行如何管理状态」这一工程难题。
4. **国产 CLI 阵容扩张**：Kimi / OpenCode / Qwen / DeepSeek 占 8 席 4 席，且 OpenCode #45996 已实际接入腾讯 mimo 模型——国产编码智能体与国产大模型正在互相打通。
