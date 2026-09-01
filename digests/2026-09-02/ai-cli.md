# AI CLI 工具社区动态日报（2026-09-02）

> 生成时间：2026-09-02 02:30 CST ｜ 数据窗口：近 24h（截至 2026-09-01 18:33 UTC）
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> ⭐ 信息来源：8 个 AI 编码 CLI 工具 + Claude Code Skills（DeepSeek Harness 持续在榜）。
> 说明：下表「活跃 Issue / PR」为 GitHub 近 24h 窗口内被创建或更新的条目数（API 上限 100，达上限即记为 ≥100）。

## 今日总览

今日 CLI 圈两条主线：**① Kimi Code 打破约 46 天的静默，正式放出 1.50.0（#2632），并带来「像 codex 一样 `$ list skills`」（#742）与一键迁移更新流（#2630）**——国产 CLI 格局出现久违的变量；**② Claude Code 今日双发版（v2.1.252 → v2.1.257，09-01），但窗口内冒出两个超高互动 issue**：`#38335`（Claude Max 额度异常快速耗尽，⭐545/💬841，全场互动最高）与 `#31005`（支持 AGENTS.md 与 .agents/skills/，⭐459）。Codex 同日稳定版 v0.152.0 落地后又连发两个 alpha（v0.153.0-alpha.1/2），迭代节奏持续；Qwen Code 以 80 个 PR、评论密度全场最高（#9607 单条 126💬）继续平台化狂奔；OpenCode 58 个 PR 聚焦 provider 路由与体验打磨。

## 工具动态对比表

| 工具 | 最新版本（窗口内） | 窗口活跃 Issue | 窗口活跃 PR | 活跃度 |
|------|-------------------|---------------|------------|-------|
| Claude Code | v2.1.257 (09-01) | ≥100 | 0 | 🔥 高 |
| OpenAI Codex | rust-v0.152.0 (稳定, 09-01) + v0.153.0-alpha.1/2 (09-01) | 86 | 14 | 🔥 高 |
| GitHub Copilot CLI | v1.0.83-1 (09-01) | 32 | 0 | 🟠 中 |
| Kimi Code CLI | 1.50.0 (09-01) | 2 | 3 | 🟢 回暖 |
| OpenCode | v1.18.25 (08-28) | 42 | 58 | 🔥 高 |
| Qwen Code | cua-driver-rs-v0.20.3 (子包, 09-01) | 20 | 80 | 🔥 高 |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.4 (09-01) | 0 | 0 | 🟡 在榜 |
| Gemini CLI | v0.59.0-nightly (09-01) | ≥99 | 1 | 🟡 低 |

## 各工具详情

### Claude Code（anthropics/claude-code）
- **发版**：窗口内连发两版——v2.1.252（08-31）、v2.1.257（09-01），日更节奏恢复。
- 🔥 **`#38335` Claude Max 额度异常快速耗尽（全场互动最高）**：⭐545 💬841——「自 3 月 23 日起 session 额度消耗异常快」，社区大规模共鸣，触及定价/额度体验核心痛点。
- 🔥 **`#31005` 支持 AGENTS.md 与 .agents/skills/**：⭐459——社区长期诉求，指向「项目级 agent 配置 + 技能目录」的共识方向。
- **桌面/连接稳定性**：
  - `#85891`「Claude Desktop（Win11）主窗口始终置顶其他应用」⭐122 💬55；
  - `#34255`「Remote Control 自动重连失效，连接频繁掉线」⭐106 💬70；
  - `#84352`「已 CVP 审批的组织仍收到 cyber safeguard 拦截」⭐26 💬186（评论极高，企业级合规痛点）。
- `#44243`「内置 Slack 连接支持多工作区」⭐94 💬41。
- **结论**：Claude Code 双发版稳节奏，但「额度异常耗尽 + 桌面置顶 + Remote Control 重连」三条反馈线直击日常可用性，值得所有高频用户关注。

### OpenAI Codex（openai/codex）
- **发版**：**稳定版 rust-v0.152.0（09-01）落地，同日再连发两个预发布 v0.153.0-alpha.1 / alpha.2（09-01）**，外加 v0.152.0-alpha.7.2——稳定与 alpha 双通道并行高速迭代。
- 🔥 **`#11061` 跨机器轻松共享用户偏好**：⭐84 —— 多机配置同步成高频诉求。
- **回归与审批**：`#37403`「[macOS][regression] Desktop 无法恢复 Remote Control / CLI 线程」⭐34 💬45；`#39973`「无降级地移除 approval_policy=untrusted，削弱执行审批」⭐35 💬14。
- **资源泄漏**：`#30408`「MCP server 进程泄漏：每线程进程从不清理（9+ GB RSS）」⭐8 💬34——长会话内存隐患。
- **多 agent**：`#20077`「MultiAgentV2 spawn_agent 默认全量历史 fork，拒绝 agent_type/model」⭐16 💬12；`#27117`「Windows 独立更新从 pwsh 继承 PSModulePath 进 powershell.exe」⭐19 💬27。
- **结论**：Codex 稳定版后迅速回到高频 alpha 节奏，跨机偏好同步、Remote Control 回归、MCP 内存泄漏是三条最突出的反馈线。

### GitHub Copilot CLI（github/copilot-cli）
- **发版**：最新 v1.0.83-1（09-01 稳定），窗口内无新发版。
- 窗口内 32 issue / 0 PR，整体偏修复与体验：
  - `#13`「CLI 输入应支持 vi/vim 模式」⭐97（最高赞，已 closed）；
  - `#4438`「disable-model-invocation: true 让 skill 不可达而非仅 manual」⭐5；
  - `#3688`「仓库级自定义 agent 相对 git root 解析，但 skills 与 .mcp 不跟随」⭐3；
  - `#4525`「1.0.81-1 在成功的现代 server/discover 后又发 legacy initialize」⭐0 💬4；
  - `#4414`「BYOK 自定义 provider 在请求到达前返回本地 403」「#4113」ACP 模式未实现 session/close。

### Kimi Code CLI（MoonshotAI/kimi-cli）
- 🟢 **打破约 46 天静默，正式放出 1.50.0（#2632，09-01）**——国产 CLI 久违的动作。
- 窗口内 2 issue / 3 PR，亮点：
  - `#742`「Add `$ list skills` like codex」—— 对齐 Codex 的技能列表体验；
  - `#2630`「feat(shell): deprecation-aware update flow with one-key migration to Kimi Code」—— 一键迁移更新流；
  - `#1292`「调用 Task 时有时卡住」、`#1287`「执行上一任务时无法为下一任务写 prompt」（已 closed）。
- **结论**：Kimi 破冰，方向集中在「技能可见性 + 平滑迁移」，是国产 CLI 格局的重要信号。

### OpenCode（anomalyco/opencode）
- **发版**：最新仍为 v1.18.25（08-28），窗口内无新发版。
- **42 新 issue + 58 PR**，亮点：
  - `#20235`「[FEATURE] 请求 GitHub Copilot 自动模型路由 API 接入 + chat.model 插件」⭐38 💬10（已 closed，对标 Copilot 路由能力）；
  - `#10490`「[Feature] 增加禁用 copy-on-select 的配置项」⭐34 💬18；
  - `#1010`「使用 OpenRouter 时允许选择推理 provider」⭐21 💬12（已 closed）；
  - `#3439`「[FEATURE] 自定义模型别名」⭐11 💬11（已 closed）；
  - `#34344`「opencode models 的无限用量漏洞」⭐11 💬7；
  - PR `#26861`「fix(tui): 长会话中旧消息消失」⭐8 💬2。

### Qwen Code（QwenLM/qwen-code）
- **发版**：子包 cua-driver-rs-v0.20.3（09-01）。
- **20 issue + 80 PR、评论密度全场最高**，重点 PR（互动）：
  - `#9607`「fix(core): 支持 Qwen3 的混合思考流」💬126；
  - `#9260`「fix(web-shell): /clear 后保留手动会话名」💬90；
  - `#9590`「feat: 支持 provider-aware 推理控制」💬53；
  - `#9768`「feat(review): 把 coverage 做成密封、分类的账本」💬52；
  - `#9940`「fix(review): 把已带出的 findings 回帖到其线程并 resolve 已修复项」💬46；
  - `#9739`「feat(core): 绑定会话 shell 中通过 `gh pr create` 创建的 PR」💬45。
- **结论**：Qwen Code 继续沿「混合思考 + web-shell 工作流 + provider-aware 推理 + code review 账本」的平台化路线狂奔，工程密度惊人。

### DeepSeek Harness ⭐（deepseek-ai/deepseek-harness，CLI 名 `dsh`）
- 持续在榜。MIT 许可、TypeScript monorepo，DeepSeek 官方开源编码智能体运行时（对标 Claude Code / OpenCode）。
- 窗口内无社区 issue/PR，但有预发布 **dsh-v0.1.2-alpha.4（09-01）**，社区活动集中在 releases 与 Discussions。

### Gemini CLI（google-gemini/gemini-cli）
- **发版**：v0.59.0-nightly（09-01）—— 仅 nightly，无新稳定版。
- 窗口内 ≥99 活跃 / 1 PR，集中在 agent 可靠性与路线图：
  - `#21409`「Generalist agent 卡死」⭐8 💬8；
  - `#22323`「Subagent 在 MAX_TURNS 后恢复被报成 GOAL success，掩盖中断」⭐2 💬13；
  - `#19873`「用零依赖 OS 沙箱 + 执行后做模型 bash affinity」⭐1 💬9；
  - `#21968`「Gemini 不够充分地使用 skills 与 sub-agents」⭐2 💬6；
  - `#15269`「缺少 Subagent Hook Events」⭐0 💬8；`#22745`「评估 AST-aware 文件读/搜索/映射的影响」⭐1 💬7。

## Claude Code Skills（anthropics/skills）
- 窗口内 3 issue / 11 PR（无新发版），亮点：
  - `#1643`「Proposal: codehealth-mcp，在 agent 检查点设可维护性闸门」—— 把代码健康度做成 agent 门禁；
  - `#1669`「mcp-builder: evaluation.py 在 Windows 上丢弃已完成的运行——write_text() 问题」；
  - `#1698` / `#1700`「claude-api skill 中 live-sources.md 存在 4 个死链，已修复」；
  - `#1704`「Update claude-api skill: Claude Fable 5.1 / Mythos 5.1, Managed Agents updates」—— 同步 Anthropic 新模型；
  - `#1703`「Add md2video-audio skill」、`#1702`「Add loopify: 常驻 brief + 一行 /loop 处理重复任务」；
  - `#1694`「fix(skill-creator): 解决 Windows 评估 harness 管道读取与探针命令」。

## 横向观察
1. **Kimi 破冰，国产 CLI 两极化缓解**：Kimi 1.50.0（#2632）打破约 46 天静默，带来技能列表与一键迁移；但 DeepSeek Harness 仍仅有 alpha 预发布、无社区 PR，国产阵营内部分化仍在。
2. **Claude Code 双发版 + 两条超高互动反馈**：v2.1.257 稳节奏，`#38335`（额度耗尽 545👍）与 `#31005`（AGENTS.md 459👍）说明「额度体验」与「项目级 agent 配置」是当下最痛的两个点。
3. **Codex 稳定 + alpha 双通道高速迭代**：v0.152.0 稳定落地同日即发 v0.153.0-alpha，跨机偏好同步与 MCP 内存泄漏成焦点。
4. **Qwen / OpenCode 领跑平台化与 provider 路由**：Qwen 80 PR（混合思考 + review 账本）、OpenCode 58 PR（Copilot 路由接入 + 模型别名）共同指向「多 provider 路由 + 更强 agent 编排」的产品方向。
