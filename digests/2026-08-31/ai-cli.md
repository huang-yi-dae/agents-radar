# AI CLI 工具社区动态日报（2026-08-31）

> 生成时间：2026-08-31 02:30 CST ｜ 数据窗口：2026-08-30 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> ⭐ 信息来源：8 个 AI 编码 CLI 工具 + Claude Code Skills（DeepSeek Harness 持续在榜）。
> 说明：下表「活跃 Issue / PR」为 GitHub 近 24h 窗口内被创建或更新的条目数（API 上限 100，达上限即记为 ≥100）。

## 今日总览

今日 CLI 圈两条主线：**① Codex 连发三个 alpha（rust-v0.152.0-alpha.4/5/6，其中 alpha.6 与 alpha.5 均在今日）**，迭代节奏重新提速；**② OpenCode 的 `[FEATURE] 原生 session goals /goal`（#27167，139👍/77💬）成为全场互动最高的功能请求**，社区对「目标驱动型 agent」的渴望明确。Claude Code 今日无新发版（仍 v2.1.251），但桌面端崩溃（Windows MSIX 自动更新覆盖运行中的 claude.exe）与一处名为 `heron_brook` 的 prompt 段注入 bug（#80988，66👍/36💬）集中爆发。Qwen Code 以 20 个 PR、评论密度全场最高（#9607 单条 116💬）继续平台化狂奔；Kimi 连续约 46 天无发版。国产 CLI（Kimi / OpenCode / Qwen / DeepSeek）占 8 席中 4 席格局不变。

## 工具动态对比表

| 工具 | 最新版本（窗口内） | 窗口活跃 Issue | 窗口活跃 PR | 活跃度 |
|------|-------------------|---------------|------------|-------|
| Claude Code | v2.1.251 (08-28) | 100 | 0 | 🔥 高 |
| OpenAI Codex | rust-v0.152.0-alpha.6/.5/.4 (08-31/30) | 100 | 1 | 🔥 高 |
| GitHub Copilot CLI | v1.0.82 (08-29) | 13 | 0 | 🟠 中 |
| Kimi Code CLI | 1.49.0 (07-16) | 3 | 0 | 🔴 静默 |
| OpenCode | v1.18.25 (08-28) | 100 | 19 | 🔥 高 |
| Qwen Code | v0.22.3-nightly (08-29) | 100 | 20 | 🔥 高 |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.2 (08-30) | 0 | 0 | 🟡 在榜 |
| Gemini CLI | v0.59.0-nightly (08-31) | 100 | 0 | 🟡 低 |

## 各工具详情

### Claude Code（anthropics/claude-code）
- **发版**：窗口内无新发版，最新仍为 v2.1.251（08-28），日更节奏暂歇。
- 🔴 **`heron_brook` prompt 段注入（高互动）**：#80988「v2.1.219 的 `heron_brook` prompt 段注入『不要调用 AgentTool……』指令」⭐66 💬36 —— 系统 prompt 段硬性抑制子 Agent 调用，被用户质疑「反向削弱多 agent 编排能力」；这是近期最值得关注的内部行为回归。
- 🔴 **桌面端崩溃集中（Windows MSIX 自动更新）**：
  - #85199「Claude Desktop 反复崩溃，需『高级选项 → 修复』」⭐6 💬43；
  - #83932「Windows 自动更新直接覆盖运行中的 claude.exe + CoworkVMService（0x800…）」⭐0 💬17；
  - #81992「反复进入『Modified, NeedsRemediation』状态无法启动」⭐0 💬15；
  - #81306「崩溃卡死 MSIX 包，需手动重装」、#82134「自动更新在 hang 时损坏包注册」。
- #83403「浏览器预览渲染 Cloudflare Turnstile 时 Desktop 崩溃」⭐3 💬17；#60562「服务端限流破坏并行 agent 工作流，请求透明化」⭐4 💬6。
- **结论**：Claude Code 桌面端的「自动更新覆盖运行进程 + 包注册损坏」是 Windows 用户的高频痛点；`heron_brook` 抑制 AgentTool 的回归值得所有多 agent 编排用户警惕。

### OpenAI Codex（openai/codex）
- **发版**：**连发三个 alpha —— rust-v0.152.0-alpha.4（08-30）、alpha.5 与 alpha.6（均 08-31）**，预发布通道重新提速（继 08-29 稳定版 v0.151.0 之后）。
- 🔥 **TUI 输出可读性**：#39903「增加选项禁用『Ran N commands』折叠、始终展示已执行命令」⭐70 💬52 —— 全场互动最高的 issue，透明化执行过程是高频诉求。
- **容量与调度**：#28507「所选模型容量已满，请换模型」⭐40 💬43；#38350「周期性定时任务成功执行后自动禁用」⭐0 💬58（评论极高，自动化稳定性问题）。
- **多 agent 管理**：#22321「增加 Agent View 在 TUI 中统一管理多个 Codex agent」⭐42 💬15。
- **Windows / 接入**：#41049「code-mode host 在握手阶段退出，5.6 模型不工作」⭐1 💬43；#25828「Codex 手机验证 bug，无法发送验证码」⭐5 💬29；#41290「[Windows][WSL] 切换账户后项目创建/删除失败」⭐8 💬19；#14708「Ctrl+C 立即退出，请求双击确认或非退出行为」⭐20 💬7。
- **结论**：Codex 在稳定版落地后迅速回到高频 alpha 节奏，TUI 透明化与定时任务稳定性是当前最突出的两条反馈线。

### GitHub Copilot CLI（github/copilot-cli）
- **发版**：最新 v1.0.82（08-29 稳定），窗口内无新发版。
- 窗口内 13 issue / 0 PR，整体偏修复：
  - #4027「工具 'str_replace' 不存在」⭐13 💬1（最高赞）；
  - #1285「组织级 Agent 不显示」⭐9 💬8；
  - #4612「失控的 FileWatch host-event 循环冻结 TUI 并将调试日志撑到 13 GB」⭐1 💬8（与 08-28 同源问题，仍未根治）；
  - #2369「无法滚动查看长结果」、#2861「compaction 失败：模型返回空响应」、#3978「切到 BYOK 后错误切回旧模型」、#4594「自定义 agent 的 web/search 别名绑定 0 工具（CLI 1.0.81-9）」、#4660「Remote ADO MCP 在 v1.0.81 WAM 下 OAuth 失败」。

### Kimi Code CLI（MoonshotAI/kimi-cli）
- 最新稳定版仍为 1.49.0（07-16），窗口内 3 条 issue，连续约 46 天无新发版，持续静默。
- #2629「UnicodeEncodeError: 'gbk' codec 无法编码 '\u0133'」—— Windows GBK 编码老问题；
- #2628「模型发出 Read 工具调用而非 Write/Edit（文本说『正在调用 Write』）」；
- #2627「Remote Control 登录在 iPadOS 16.6 无法开始」。

### OpenCode（anomalyco/opencode）
- **发版**：最新 v1.18.25（08-28），窗口内无新发版。
- **31 新 issue + 19 PR**，亮点：
  - 🔥 #27167「[FEATURE] 原生 session goals，支持 /goal」⭐139 💬77 —— **全场互动最高的功能请求**，明确指向「目标驱动型 agent」；
  - #20235「[FEATURE] 请求 GitHub Copilot 自动模型路由 API 接入 + chat.model 插件」⭐29 💬9（对标 Copilot 路由能力）；
  - #19130「Windows ARM64 原生：OpenTUI 因 bun:ffi dlopen TinyCC 失败无法初始化」⭐13 💬22；
  - #25038「长时 shell 命令（如 Gradle 构建）即便 BUILD SUCCESSFUL 后仍 hang」⭐10 💬13；
  - #20902「bash 工具在命令派生子进程时 hang」⭐9 💬10；
  - #21658「模型触达输出 token 上限时自动续写（finish_reason: 'length'）」⭐12 💬4；#17471「Azure AI Foundry Microsoft Entra (OAuth) 鉴权」⭐12 💬4；
  - PR #41496「fix(tui): 展示嵌套子 agent 链的权限提示」⭐2 💬11。

### Qwen Code（QwenLM/qwen-code）
- **发版**：v0.22.3-nightly（08-29）。
- **20 PR、评论密度全场最高**，重点 PR（互动）：
  - #9607「fix(core): 降级平衡内联思考块而非让整轮失败」💬116；
  - #9441「fix(core): 当 PreToolUse hook 返回 ask 时展示编辑 diff」💬88；
  - #9590「feat: 支持 provider-aware 推理控制」💬52；
  - #8583「feat(web-shell): 实验性 session 工作流驾驶舱」💬49；
  - #9768「feat(review): 把 coverage 做成密封、分类的账本」💬48；
  - #10429「fix(ci): 恢复因 head 移动/503/draft 丢失的 /resolve 请求」💬46；
  - #9940「fix(review): 把已带出的 findings 回帖到其线程并 resolve 已修复项」💬40；
  - #9466「refactor: 把 rewind 映射锚定到稳定 prompt 身份」💬40。
- **结论**：Qwen Code 继续沿「思考块降级 + web-shell 工作流驾驶舱 + 推理控制 + code review 账本」的平台化路线狂奔，工程密度惊人。

### DeepSeek Harness ⭐（deepseek-ai/deepseek-harness，CLI 名 `dsh`）
- 持续在榜。MIT 许可、TypeScript monorepo，DeepSeek 官方开源编码智能体运行时（对标 Claude Code / OpenCode）。
- 窗口内无新 issue/PR，但**有预发布 dsh-v0.1.2-alpha.2（08-30）**，社区活动集中在 releases 与 Discussions。

### Gemini CLI（google-gemini/gemini-cli）
- **发版**：v0.59.0-nightly（08-31 / 08-30）—— 仅 nightly，无新稳定版。
- 窗口内 100 活跃 / 2 新 issue，集中在 agent 可靠性与路线图：
  - #3132「[Agents] Post V1.0 Work」⭐50 💬45 —— 高赞 agent 路线规划；
  - #21409「Generalist agent 卡死」⭐8 💬8；#22323「Subagent 在 MAX_TURNS 后恢复被报成 GOAL success，掩盖中断」⭐2 💬13；
  - #19873「用零依赖 OS 沙箱 + 执行后做模型 bash affinity」⭐1 💬8。

## Claude Code Skills（anthropics/skills）
- 窗口内 8 活跃 / 2 新 issue / 2 新 PR：
  - #1691 / #1692「WATERMARK REMOVER」—— 一个去水印工具 skill（引来社区讨论）；
  - #1696「fix(skill-creator): 解决 Windows 评估 harness 管道读取与探针命令」、#1694「[skill-creator] Trigger-eval harness 在 Windows 上因 select() 管道静默损坏」—— Windows 兼容线持续；
  - #1571「Add autoplex: 自主多阶段计划执行 skill」；#1681「fix(skill-creator): 支持直接执行 package_skill.py」；#87「docx skill 增加嵌套表格提取」。

## 横向观察
1. **Codex 重回高频 alpha 节奏**：稳定版 v0.151.0（08-29）落地后仅隔一天就连发三个 alpha（v0.152.0-alpha.4/5/6），迭代明显提速，对评估多编码 agent 的大鹅是活跃度信号。
2. **目标驱动型 agent 成共识诉求**：OpenCode #27167（/goal，139👍）与 Codex #22321（Agent View 多 agent 管理）共同指向「让 agent 带目标、可编排多个子 agent」的产品方向。
3. **Claude Code 桌面端脆弱性集中暴露**：Windows MSIX 自动更新覆盖运行进程 + 包注册损坏 + `heron_brook` 抑制 AgentTool 的 prompt 回归，三者叠加值得 Windows 用户与多 agent 编排者警惕。
4. **国产 CLI 两极化加剧**：Qwen / OpenCode 高频贡献领跑，Kimi 静默 46 天、DeepSeek Harness 仅有 alpha 预发布无社区 PR——国产阵营内部活跃度分化明显。
