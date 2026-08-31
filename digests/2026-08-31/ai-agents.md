# OpenClaw 生态社区动态日报（2026-08-31）

> 生成时间：2026-08-31 02:30 CST ｜ 数据窗口：2026-08-30 00:00 UTC 起近 24h
> 本报告由 agents-radar 自动化代理人工撰写，全程不调用任何外部大模型 API。
> ⭐ 信息来源：OpenClaw 主仓 + 12 个 peer 项目（NanoBot / Zeroclaw / PicoClaw / NanoClaw / NullClaw / IronClaw / LobsterAI / TinyClaw / CoPaw / Moltis / ZeptoClaw / EasyClaw）。
> 说明：「活跃 Issue / PR」为 GitHub 近 24h 窗口内被创建或更新的条目数。

## 今日总览

今日 OpenClaw 生态最大事件是 **OpenClaw 主仓放出稳定版 v2026.8.1（08-31）**，结束了此前连续的 beta 节奏；同日主仓合并潮涌——**45 个 PR、会话目录刷新风暴（#123535，167💬）成全场评论最高**。社区主线围绕「**多账户 provider 用量透明化 + 安装策略安全确认**」展开（#132454 / #132453 双 PR 暴露 per-account provider usage，#116489 / #120900 强制安装策略告警确认）。Peer 侧，**Zeroclaw 以 Hailo-Ollama 原生支持（#9109，66💬）与 zerorelay 盲中继 + 原生 mTLS 入网（#10142，49💬）领跑安全/边缘算力线**；CoPaw 聚焦长期记忆（ReMeLightMemoryCard reranker 面板）与 workspace 级预加载；Moltis 与 EasyClaw 同日发版。NullClaw / TinyClaw / ZeptoClaw 仍静默。

## OpenClaw 主仓（openclaw/openclaw）

- **发版**：🎉 **v2026.8.1（2026-08-31，稳定版）**—— 继 08-29 beta.1 后的首个稳定通道版本。
- **45 PR + 4 issue**，高互动 PR：
  - 🔥 #123535「fix(ui): 避免会话目录刷新风暴」💬167 —— 全场评论最高，UI 高频刷新导致卡顿的根因修复；
  - #132454「feat(ui): 按账户展示 provider 用量」💬66；#132453「feat(gateway): 暴露 per-account provider usage」💬42 —— **多账户用量透明化**双线推进；
  - #130993「fix: Responses 会话在触达上下文上限前先 compact」💬54；
  - #116489「feat(security): 安装策略告警需显式确认」⭐1 💬49；#120900「feat(ui): 复核安装策略告警」💬44 —— **安全边界确认**；
  - #128995「feat: 聊天头部提供完整 session 操作」💬49；#123975「fix(scripts): 超时/信号时清理 tsgo 进程树」💬47。

## Peer 项目动态

### Zeroclaw（zeroclaw-labs/zeroclaw）— 安全 / 边缘算力领跑
- 8 issue + 17 PR（v0.8.4，08-02）。高互动：
  - #9109「feat(providers): 原生 Hailo-Ollama 支持」💬66 —— 把 Ollama 推理下沉到 Hailo 加速棒，边缘 AI 算力；
  - #10142「feat(zerorelay): 盲中继 + 原生 mTLS 入网的安全传输」💬49（高风险，标记为需作者确认）；
  - #9535「feat(runtime): 把上下文压缩锚定到模型窗口比例」💬44；
  - #9420「fix(anthropic): 支持存储的 OAuth profiles」💬36；#9740「feat(channels): VoiceHost WebSocket 桥接」💬33；
  - #9582「feat(plugins): 对插件 wasi:http 强制 host-owned 出网策略」💬26（安全）。

### CoPaw（agentscope-ai/CoPaw）— 长期记忆 / 工作区预加载
- 15 issue + 13 PR（v2.2.0-beta.3，08-28）。
  - #7298「Desktop/Docker 捆绑 OpenSSL 3.0.x TLS 栈（Python 3.11）」💬9（兼容性 bug）；
  - #6399「feat: 给 ReMeLightMemoryCard 加 reranker UI 配置面板」💬9（长期记忆检索增强）；
  - #7183「feat(skills): workspace 级预加载配置」💬7；#7420「工具结果丢失导致重复派发」💬7；#7377「Agent Loop 模式配置不跨任务持久化」💬5。

### IronClaw（nearai/ironclaw）— 设计系统 / 模型能力发现
- 9 PR（ironclaw-v1.4.0，08-27）。
  - #7831「设计系统 Phase 3a 基础：Chromatic lane + 缺失 token 轴」💬7；#7997「fix(loop): 主导重复输出时终止并限制交互墙钟」；#7998「feat(llm): 通过发现保留 NEAR AI 模型能力」；#7992「ci: 统一有界集成执行」。

### NanoBot（HKUDS/nanobot）— 搜索 / 渠道扩展
- 16 PR（v0.3.0，07-25）。#5234「feat(agent): 集成 mst-python 作为元搜索 provider」💬7；#5505「加 AnySearch 作为免 key 匿名配额搜索 provider」💬7；#5531「飞书渠道应整合多轮回复为单条流式卡片」；#5580「fix(session): 把持久化移出事件循环」。

### NanoClaw（qwibitai/nanoclaw）— 渐进修复
- 14 PR + 3 issue（v2.3.0，08-24）。#3505「fix: 通过所选 mailbox mounts 路由附件」；#2301「feat(add-github): polling 模式 + 安全 OneCLI secret 合并」；#2317「feat(skills): 加 /add-voice-transcription-free-whisper skill」；#3676「feat(skills): 确定性 apply 指令」。

### LobsterAI（netease-youdao/LobsterAI）— 网易于内部协同
- 14 PR + 1 issue（2026.8.28）。#1698「有道龙虾启动状态下，安装智企帝王蟹必现 gateway 端口冲突和进程竞争」💬4 —— 网易系两款 AI 产品同机共存时的端口冲突，提示同机多 agent 网关需端口规划。
- 其余多为 CI 依赖 bump（trufflehog / actions/stale / checkout）。

### Moltis（moltis-org/moltis）— 同日发版
- 🎉 **RELEASE 20260830.01（2026-08-31）**。#1247「fix(sandbox): 在 arm64 Docker daemon 上丢弃 DMI sysfs 掩码」⭐3 💬2；#1248「fix(exec): 尊重显式 null 节点选择」；#1085「Docker 沙箱在 arm64 失败：/sys/class/dmi 只读挂载」。

### EasyClaw（gaoyangz77/easyclaw）— 同日发版
- 🎉 **RELEASE v1.8.119（2026-08-31）**。窗口内 0 活跃（轻量维护）。

### 静默项目
- **NullClaw**（v2026.5.29）仅 1 个 docker deps bump PR；**TinyClaw**（v0.0.20）、**ZeptoClaw**（v0.9.2）窗口内 0 活跃。
- **PicoClaw**（nightly 07-02）：#3222「refactor(deltachat): 清理实现 -200LOC」💬18；#3351「自动压缩物理删除 session 原始记录，失忆后无可恢复」。

## 跨生态对比（OpenClaw vs peers）

| 维度 | OpenClaw 主仓 | Zeroclaw | CoPaw | IronClaw | NanoBot |
|------|--------------|----------|-------|----------|---------|
| 今日发版 | v2026.8.1（稳定） | — | — | — | — |
| 窗口 PR | 45 | 17 | 13 | 9 | 16 |
| 焦点 | 多账户用量透明 / 安全确认 | 边缘算力 / 安全传输 | 长期记忆 / 预加载 | 设计系统 / 模型能力 | 搜索 / 渠道 |
| 高互动 | #123535 (167💬) | #9109 (66💬) | #7298 (9💬) | #7831 (7💬) | #5234 (7💬) |

**观察**：
1. **OpenClaw 主仓进入「稳定 + 治理」阶段**——稳定版落地后，社区精力转向 UI 卡顿修复、多账户用量透明、安装策略安全确认，说明产品重心从「能跑」转向「可信赖 + 可观测」。
2. **Zeroclaw 是 peers 中最活跃的安全/边缘算力探索者**：Hailo-Ollama（端侧 NPU 加速）+ zerorelay 盲中继 + 原生 mTLS，直接对标「家庭/边缘 AI 网格」的隐私与算力诉求。
3. **CoPaw 长期记忆（ReMeLightMemoryCard + reranker）与 workspace 预加载**呼应了大鹅「Agent 知识管理」兴趣层——可复用进其 Next.js/全栈实战的 Agent 上下文持久化方案。
4. **同机多 agent 网关冲突已成现实痛点**：LobsterAI 与「帝王蟹」端口冲突提示，本地跑多个 agent 网关需显式端口规划。

## 与大鹅相关的可复用点
- **CoPaw 的 workspace 级预加载 + ReMeLightMemoryCard reranker**：可作为「AI 编码 agent 的会话记忆 / 知识管理」参考实现。
- **Zeroclaw 的 host-owned egress 策略（wasi:http）**：插件沙箱出网管控思路，可借鉴到本地 Skill 安全设计。
- **OpenClaw per-account provider usage**：多模型路由 + 用量可视化的产品范式，适合其正在做的全栈 AI 工具参考。
