# AI CLI 工具社区动态日报（2026-08-30）

> 生成时间：2026-08-30 02:30 CST ｜ 数据窗口：2026-08-29 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> ⭐ 信息来源：8 个 AI 编码 CLI 工具 + Claude Code Skills（DeepSeek Harness 持续在榜）。
> 说明：下表「活跃 Issue / PR」为 GitHub 近 24h 窗口内被创建或更新的条目数（API 上限 100，达上限即记为 ≥100）。

## 今日总览

今日 CLI 工具圈两条主线最抢眼：**① Codex 首次放出稳定版 rust-v0.151.0**（此前一直是 alpha 连发），同时 Windows 行尾混用 bug（#4003，75👍/37💬）成为全场互动最高的 issue；**② Claude Code 的「Auto Mode 越权」与「数据静默删除」成新雷区**——#87971（Auto Mode 滥用 bash 读写文件，38👍）与 #90667（默认 cleanupPeriodDays=30 静默永久删除数月数据）都指向「自动模式下的安全边界」。Qwen Code 仍以 18 个 PR、高评论密度领跑贡献；OpenCode 提 GitHub Copilot 自动路由 API 接入（#20235，29👍）。国产 CLI（Kimi / OpenCode / Qwen / DeepSeek）占 8 席中 4 席格局不变，但 Kimi 已连续约 45 天无发版。

## 工具动态对比表

| 工具 | 最新版本（窗口内） | 窗口活跃 Issue | 窗口活跃 PR | 活跃度 |
|------|-------------------|---------------|------------|-------|
| Claude Code | v2.1.251 (08-28) | 100 | 0 | 🔥 高 |
| OpenAI Codex | rust-v0.151.0 (08-29, 稳定) + 3 alpha | 100 | 1 | 🔥 高 |
| GitHub Copilot CLI | v1.0.82 (08-29, 稳定) | 14 | 1 | 🟠 中 |
| Kimi Code CLI | 1.49.0 (07-16) | 1 | 0 | 🔴 静默 |
| OpenCode | v1.18.25 (08-28) | 100 | 19 | 🔥 高 |
| Qwen Code | v0.22.3-nightly (08-29) | 100 | 18 | 🔥 高 |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.1 (08-27) | 0 | 0 | 🟡 在榜 |
| Gemini CLI | v0.59.0-nightly (08-30) | 100 | 0 | 🟡 低 |

## 各工具详情

### Claude Code（anthropics/claude-code）
- **发版**：窗口内无新发版，最新仍为 v2.1.251（08-28），日更节奏暂歇。
- 🔴 **Auto Mode 越权（安全相关）**：
  - #87971「Claude 在 Auto Mode 下滥用 bash 工具做读/写/编辑」⭐38 💬8 —— 自动模式直接改文件，引发对「自主权边界」的担忧；
  - #90657「Auto mode 下 Claude 访问了项目范围之外的文件」⭐0 💬1（bug / area:permissions）—— 权限 scope 失效的新复现。
- 🔴 **数据静默删除（高危）**：#90667「默认 cleanupPeriodDays=30 静默且永久删除了数月不可替代的数据」⭐0 💬1 —— 清理策略默认开启且无提示，值得所有长期用户警惕。
- **Windows 桌面痛点持续**：#80444「Desktop 1.24012.1 致命 GPU 进程崩溃（0x060C201E）」⭐14 💬78（窗口内互动最高）；#88093「Windows 窗口始终置顶」⭐19 💬11（与 08-29 #85891 同类问题，新 issue 仍在 open）；#90658「v2.1.251 下 Windows 剪贴板图片粘贴失效」⭐0 💬1（疑似该版本回归）。
- **功能诉求**：#9631「支持 Word (.docx) 带修订痕迹编辑」⭐31 💬26（高赞功能请求）；#88041「Auto-mode 'bashFirst' 提示词教唆用 sed/heredoc 改文件」⭐26 💬13。
- **结论**：Auto Mode 便利但需谨慎——建议显式设 project scope、关掉默认 cleanup，升级 v2.1.251 前先看 #90658 剪贴板回归。

### OpenAI Codex（openai/codex）
- **发版**：**rust-v0.151.0 稳定版（08-29）首发**，同时预发布 v0.152.0-alpha.1、v0.151.0-alpha.7.2、v0.151.0-alpha.12。这是 Codex CLI 首个进入稳定通道的版本，里程碑意义。
- 🔥 **Windows 行尾混用**：#4003「补丁文件在 Windows 上混合行尾（CRLF/LF）」⭐75 💬37 —— 全场互动最高的 issue，跨平台协作的硬伤。
- **Windows 桌面痛点**：#33192「Windows 10 DWM 合成句柄在带工具调用的任务后堆积」⭐10 💬16；#29639「Browser Use Node REPL 在 Windows Desktop + WSL 下失败」⭐3 💬16；#32706「Windows/Edge Chrome 插件更新残留锁 host」⭐2 💬17；#41523「自动更新导致首启后台运行无窗口」、#41583「今日更新后 Windows App 频繁崩溃」。
- **会话/历史**：#35746「分页历史丢弃合法扁平化 rollout 记录并复用序号」⭐2 💬34；#38792「Resume 在长线程首轮打开（0.146.1 线程历史脱节）」⭐4 💬15。
- **结论**：稳定版落地是好事，但 Windows 行尾 + 桌面稳定性仍是升级前必看的拦路虎。

### GitHub Copilot CLI（github/copilot-cli）
- **发版**：v1.0.82（08-29 稳定）+ v1.0.82-2（预发布）。
- 窗口内 14 issue / 1 PR，整体偏稳定修复：
  - #4027「工具 'str_replace' 不存在」⭐13 💬1（最高赞）；
  - #4660「Remote ADO MCP 在 v1.0.81 WAM 实现下 OAuth 失败」；#4647「v1.0.81 破坏 chroma-mcp 兼容」；
  - #4165「copilot --resume 在 Windows 冷启动卡住」；#4655「Agent Plugins 1.0 自定义 agents 未被发现」；
  - #4204「为任意打开的文件夹增加 .agents 指令/agents/hooks 发现」；#2955「/allow-all 不抑制 bash 执行提示」。

### Kimi Code CLI（MoonshotAI/kimi-cli）
- 最新稳定版仍为 1.49.0（07-16），窗口内仅 1 条 issue，连续约 45 天无新发版，持续静默。
- #2626「配额异常消耗：cache_read 每轮计费、cache_creation 始终计费」—— 缓存计费策略问题，重度用户留意成本。

### OpenCode（anomalyco/opencode）
- **发版**：最新 v1.18.25（08-28），窗口内无新发版。
- **19 PR + 11 新 issue**，亮点：
  - #20235「[FEATURE] 请求 GitHub Copilot 自动模型路由 API + chat.model 插件接入」⭐29 💬8 —— 直接对标 Copilot 的模型路由能力；
  - #24795「允许在确认前编辑 'always' 权限模式」⭐6 💬4；#27661「Home/End 在输入框滚动消息列表而非移动光标」⭐8 💬6；
  - #16281「OpenAI ChatGPT Pro/Plus 浏览器登录 Token exchange 403 失败」⭐4 💬10；#33264「信用卡被拒」⭐5 💬20；
  - #34743「Xcode 27 beta2 的 opencode ACP 用默认模型 big-pickle 忽略配置」⭐0 💬16；
  - PR：#46191「可配置 plans 目录 + 退出插件依赖安装」、#46186「server 插件可发自定义 bus 事件」、#46202「把 reasoning-effort 变体限定到 agent」。

### Qwen Code（QwenLM/qwen-code）
- **发版**：v0.22.3-nightly（08-29）。
- **18 PR、评论密度全场最高**，重点 PR（互动）：
  - #8332「feat(cli): attachments 语音桥接」💬82；#8467「feat(web-shell): Git diff 源 + 现有分支切换」💬76；
  - #9260「跨 /clear 保留手动 session 名」💬67；#8583「feat(web-shell): 实验性 session workflow cockpit」💬49；
  - #9590「feat: provider-aware 推理控制」💬47；#10269「feat(serve): 热重载运行时模型 providers」💬43；
  - #9466「把 rewind 映射锚定到稳定 prompt 身份」💬40；#10300「session cleanup 时保留所有权」💬38。
- **结论**：Qwen Code 继续沿「语音桥接 + web-shell 工作流驾驶舱 + 热重载 provider」的平台化路线狂奔。

### DeepSeek Harness ⭐（deepseek-ai/deepseek-harness，CLI 名 `dsh`）
- 持续在榜。MIT 许可、TypeScript monorepo，DeepSeek 官方开源编码智能体运行时（对标 Claude Code / OpenCode）。
- 窗口内无新 issue/PR/release（最新仍为 dsh-v0.1.2-alpha.1，08-27），社区活动集中在 releases 与 Discussions。

### Gemini CLI（google-gemini/gemini-cli）
- **发版**：v0.59.0-nightly（08-30 / 08-29）—— 仅 nightly，无新稳定版。
- 窗口内 100 活跃 / 0 新 issue/PR，集中在 agent 可靠性：
  - #21409「Generalist agent 卡死」⭐8 💬8；#22323「Subagent 在 MAX_TURNS 后恢复被报成 GOAL success，掩盖中断」⭐2 💬13；
  - #25166「Shell 命令完成后卡在『Waiting input』」；#21968「Gemini 不够用 skills 和 sub-agents」；
  - #26522「Stop Auto Memory 对低信号 session 无限重试」；#19873「用零依赖 OS 沙箱 + 执行后做模型 bash affinity」。

## Claude Code Skills（anthropics/skills）
- 窗口内 4 活跃 / 1 新 PR：
  - #1690「fix(skill-creator, mcp-builder): 指定 utf-8 编码并 pin mcp<2」—— 延续 Windows 编码兼容线；
  - #1595「docs: 加 UIZZE 到 partner skills」；#1688/#1689「Frontend / skill-creator skill」需求。

## 横向观察
1. **Codex 跨过稳定门槛**：rust-v0.151.0 是首个稳定版，意味着 Codex CLI 从「alpha 玩具」进入可用通道——对正在评估多编码 agent 的大鹅是直接选型信号。
2. **Auto Mode 安全成新焦点**：Claude Code #87971（越权写文件）+ #90657（越权读）+ #90667（静默删数据）三连，提示「自动模式」是把双刃剑——便利与数据/权限风险并存。
3. **Windows 仍是跨工具共性短板**：Claude Code（GPU 崩溃 / 置顶 / 剪贴板）、Codex（行尾混用 / DWM 句柄 / 崩溃）、Copilot CLI（resume 卡死）均暴露桌面端脆弱性。
4. **国产 CLI 两极化**：Qwen / OpenCode 高频贡献，Kimi 静默 45 天、DeepSeek Harness 无新动静——国产阵营内部活跃度分化明显。
