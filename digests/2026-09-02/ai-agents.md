# OpenClaw 生态社区动态日报（2026-09-02）

> 生成时间：2026-09-02 02:30 CST ｜ 数据窗口：近 24h（截至 2026-09-01 18:33 UTC）
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> ⭐ 信息来源：OpenClaw 主仓 + 12 个 peer 项目（NanoBot / Zeroclaw / PicoClaw / NanoClaw / NullClaw / IronClaw / LobsterAI / TinyClaw / CoPaw / Moltis / ZeptoClaw / EasyClaw）。
> 说明：「活跃 Issue / PR」为 GitHub 近 24h 窗口内被创建或更新的条目数。

## 今日总览

今日 OpenClaw 生态最大事件是 **OpenClaw 主仓放出 v2026.8.2（09-01）**，并伴随 **166 个 PR 的合并潮**，其中 **会话目录刷新风暴修复（#123535，167💬）成全场评论最高**。社区主线延续「**多账户 provider 用量透明 + 安装策略安全确认**」治理方向（#116489 / #120900 安装策略告警确认双线）。Peer 侧，**Zeroclaw 以 token 用量上账（#9713，65💬）与上下文压缩锚定模型窗口比例（#9535，45💬）领跑运行时可观测线**；**CoPaw 同日发布 v2.2.0-beta.6，长期记忆 reranker UI（#6399）与 per-session 模型覆盖（#5992）持续推进**；NanoBot、PicoClaw、IronClaw 均有活跃贡献。NullClaw / TinyClaw / ZeptoClaw 仍静默或仅依赖 bump。

## OpenClaw 主仓（openclaw/openclaw）

- **发版**：🎉 **v2026.8.2（2026-09-01）**—— 继 08-31 v2026.8.1 后的连续稳定通道迭代。
- **166 PR + 34 issue**，高互动 PR：
  - 🔥 #123535「fix(ui): 避免会话目录刷新风暴」💬167 —— 全场评论最高，UI 高频刷新导致卡顿的根因修复；
  - #130993「fix: Responses 会话在触达上下文上限前先 compact」💬54；
  - #116489「feat(security): 安装策略告警需显式确认」⭐2 💬49；#120900「feat(ui): 复核安装策略告警」💬44 —— **安全边界确认**；
  - #128995「feat: 聊天头部提供完整 session 操作」💬49；
  - #123975「fix(scripts): 超时/信号时清理 tsgo 进程树」💬47。

## Peer 项目动态

### Zeroclaw（zeroclaw-labs/zeroclaw）— 运行时可观测 / 安全领跑
- v0.8.4（08-02，窗口内无新发版）。21 issue + 79 PR，高互动：
  - #9713「feat(runtime): 在 history-trim 事件上暴露 token 用量上账」💬65 —— 把 token 消耗做成可观测指标，运行时经济性透明化；
  - #9819「fix(multimodal): 像素级图像校验，防止损坏图像从代理流出」💬46；
  - #9535「feat(runtime): 把上下文压缩锚定到模型窗口比例」💬45；
  - #9487「RFC: Runtime-owned 会话与传输面适配器」💬31；
  - #9582「feat(plugins): 对插件 wasi:http 强制 host-owned 出网策略」💬27（已 closed，安全）。

### CoPaw（agentscope-ai/CoPaw）— 长期记忆 / 工作区预加载
- 🎉 **v2.2.0-beta.6（2026-09-01）**。31 issue + 33 PR：
  - #6399「feat: 给 ReMeLightMemoryCard 加 reranker UI 配置面板」💬10（长期记忆检索增强）；
  - #5992「Add per-session model overrides」💬9（per-session 模型覆盖）；
  - #7420「工具结果丢失导致重复派发」💬8；#7066「fix(drivers): 为 OAuth2 auth-code provider 持久化轮换后的 refresh_token」💬8；
  - #7450「主 agent + 多子 agent 时，需用户问『进度如何』主 agent 才查询子 agent 状态」💬5（多子 agent 编排体验）。

### NanoBot（HKUDS/nanobot）— 搜索 / 渠道扩展
- 6 issue + 19 PR（v0.3.0，07-25）。#5251「Feature: 给 WebUI 加 MCP Apps host 支持」💬3；#2061「Bug: 工作区描述内无法复制文件」💬3；#5622「fix(dream): 停止把 SOUL/USER/MEMORY 重复塞进 Dream prompt」；#5619「feat(runtime-context): 允许 block 退出历史持久化」。

### PicoClaw（sipeed/picoclaw）— 边缘 / 渠道
- 3 issue + 4 PR（nightly，07-02）。#3269「[BUG] MCP server 连接失败会导致 agent loop 卡死」💬8；#3299「Add native Exa web search provider」💬5（原生 Exa 网页搜索）；#3345「Proposal: 面向家庭边缘计算的轻量 PicoClaw worker 模式」。

### NanoClaw（qwibitai/nanoclaw）— 渐进修复
- 2 issue + 14 PR（v2.3.0，08-24）。#3646「fix(sweep): 让 idle timeout 可配置并应用到两条 kill 路径」；#3581「refactor(providers): 声明运行时 provider 契约」。

### IronClaw（nearai/ironclaw）— 设计系统 / 工具
- 15 issue + 23 PR（ironclaw-v1.4.0，08-28）。#7984「fix(tools): 把 tool_search 回复尺寸对齐 first-look envelope」💬9；#7831「ci(webui): 把 Storybook 发布到 Chromatic 作为非阻塞 lane」💬9；#7977「fix(loop): 主导重复输出时终止并限制交互墙钟」。

### LobsterAI（netease-youdao/LobsterAI）— 网易于内部协同
- 13 issue + 9 PR（2026.8.28）。#1614「能否把 hermes-agent 作为 AI 引擎之一？」💬3；#1622「无法添加自定义模型」、#1627「稍复杂任务客户端就崩」、#1632「切到本地模型后原 skill 不可用，如何安装 skill？」—— 反映网易系多模型/多 skill 集成的现实摩擦。

### Moltis（moltis-org/moltis）— 沙箱 / 鉴权
- #1251「Fix doctor 对 streamable HTTP MCP server 的校验」💬5；#1249「fix(auth): 让 Docker loopback-only 部署算作本地」💬2；#1112「[Bug] 关掉 auth 似乎没关掉 auth（Docker）」。

### 静默 / 轻维护项目
- **NullClaw**（v2026.5.29）、**TinyClaw**（v0.0.20）窗口内 0 活跃；**ZeptoClaw**（v0.9.2）仅有 rust 依赖 bump PR；**EasyClaw**（v1.8.120，08-31）窗口内 0 活跃（轻量维护）。

## 跨生态对比（OpenClaw vs peers）

| 维度 | OpenClaw 主仓 | Zeroclaw | CoPaw | IronClaw | NanoBot |
|------|--------------|----------|-------|----------|---------|
| 今日发版 | v2026.8.2（稳定） | — | v2.2.0-beta.6 | — | — |
| 窗口 PR | 166 | 79 | 33 | 23 | 19 |
| 焦点 | 刷新风暴修复 / 安装策略确认 | token 上账 / 上下文压缩 | 长期记忆 reranker / per-session 模型 | 设计系统 / 工具 envelope | 搜索 / 渠道 |
| 高互动 | #123535 (167💬) | #9713 (65💬) | #6399 (10💬) | #7984 (9💬) | #5251 (3💬) |

**观察**：
1. **OpenClaw 主仓进入「稳定 + 治理」深水区**——连续稳定版 + 166 PR 合并潮，精力集中在 UI 卡顿根因修复与安装策略安全确认，产品从「能跑」转向「可信赖 + 可观测」。
2. **Zeroclaw 是 peers 中最活跃的运行时可观测探索者**：token 上账（#9713）+ 上下文压缩锚定模型窗口（#9535）+ 像素级图像校验，直接对标「边缘 AI 的经济性与安全」。
3. **CoPaw 长期记忆（ReMeLightMemoryCard reranker + per-session 模型覆盖）** 呼应大鹅「Agent 知识管理」兴趣层——可复用进其 Next.js/全栈实战的 Agent 上下文持久化方案。
4. **多 agent 网关/集成摩擦真实存在**：LobsterAI 的多模型/skill 集成问题与 NanoBot 的 MCP Apps host 需求，提示本地多 agent 生态仍需更好的插件与渠道抽象。

## 与大鹅相关的可复用点
- **CoPaw 的 per-session 模型覆盖 + ReMeLightMemoryCard reranker**：可作为「AI 编码 agent 的会话记忆 / 知识管理」参考实现。
- **Zeroclaw 的 token 上账与 host-owned egress 策略（wasi:http）**：运行时经济性可视 + 插件沙箱出网管控思路，可借鉴到本地 Skill 安全设计。
- **OpenClaw 安装策略显式确认 + 会话操作统一入口**：多模型路由 + 安全边界的产品范式，适合其正在做的全栈 AI 工具参考。
