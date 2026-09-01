# OpenClaw Ecosystem Daily Digest (2026-09-02)

> Generated: 2026-09-02 02:30 CST ｜ Data window: last 24h (as of 2026-09-01 18:33 UTC)
> Written by the agents-radar automation agent — no external LLM API (incl. DeepSeek) was called.
> ⭐ Sources: OpenClaw main repo + 12 peers (NanoBot / Zeroclaw / PicoClaw / NanoClaw / NullClaw / IronClaw / LobsterAI / TinyClaw / CoPaw / Moltis / ZeptoClaw / EasyClaw).
> Note: "Active Issue / PR" counts items created or updated in the 24h window.

## Today's Overview

Today's biggest event in the OpenClaw ecosystem is **OpenClaw main shipping v2026.8.2 (09-01)** alongside a **166-PR merge wave**, where **the session-catalog refresh-storm fix (#123535, 167💬) became the highest-commented item overall**. The community's main thread continues the "**multi-account provider usage transparency + install-policy safety confirmation**" governance direction (#116489 / #120900 install-policy acknowledgment). On the peer side, **Zeroclaw leads the runtime-observability line with token accounting on history-trim (#9713, 65💬) and context compaction anchored to model-window ratio (#9535, 45💬)**; **CoPaw shipped v2.2.0-beta.6 the same day, advancing long-term memory reranker UI (#6399) and per-session model overrides (#5992)**. NanoBot, PicoClaw, and IronClaw all had active contributions. NullClaw / TinyClaw / ZeptoClaw remain silent or dependency-only.

## OpenClaw Main (openclaw/openclaw)

- **Release**: 🎉 **v2026.8.2 (2026-09-01)** — continuing the stable channel after v2026.8.1 (08-31).
- **166 PR + 34 issues**, high-engagement PRs:
  - 🔥 #123535 "fix(ui): avoid session catalog refresh storms" 💬167 — highest commented overall, root-cause fix for UI stutter from高频 refresh;
  - #130993 "fix: Responses sessions compact before reaching context limit" 💬54;
  - #116489 "feat(security): require acknowledgement for install policy warnings" ⭐2 💬49; #120900 "feat(ui): review install policy warnings" 💬44 — **safety boundary confirmation**;
  - #128995 "feat: make full session actions available from chat header" 💬49;
  - #123975 "fix(scripts): clean up tsgo process trees on timeout or signal" 💬47.

## Peer Project Activity

### Zeroclaw (zeroclaw-labs/zeroclaw) — runtime observability / security leader
- v0.8.4 (08-02, no in-window release). 21 issues + 79 PRs, high engagement:
  - #9713 "feat(runtime): expose token accounting on history-trim events" 💬65 — making token consumption an observable metric, runtime economy transparency;
  - #9819 "fix(multimodal): add pixel-level image validation to prevent corrupt images from agent" 💬46;
  - #9535 "feat(runtime): anchor context compaction to model window ratio" 💬45;
  - #9487 "RFC: Runtime-owned conversation sessions and transport surface adapters" 💬31;
  - #9582 "feat(plugins): enforce a host-owned egress policy on plugin wasi:http" 💬27 (closed, security).

### CoPaw (agentscope-ai/CoPaw) — long-term memory / workspace preload
- 🎉 **v2.2.0-beta.6 (2026-09-01)**. 31 issues + 33 PRs:
  - #6399 "feat: add reranker UI config panel to ReMeLightMemoryCard" 💬10 (long-term memory retrieval enhancement);
  - #5992 "Add per-session model overrides" 💬9;
  - #7420 "Tool results lost to agent + same command re-dispatched after write_file" 💬8; #7066 "fix(drivers): persist rotated refresh_token for OAuth2 auth-code providers" 💬8;
  - #7450 "With main+sub agents, user must ask 'progress?' before main queries sub-agent status" 💬5 (multi-sub-agent orchestration UX).

### NanoBot (HKUDS/nanobot) — search / channel expansion
- 6 issues + 19 PRs (v0.3.0, 07-25). #5251 "Feature: Add MCP Apps host support to the WebUI" 💬3; #2061 "Bug: Unable to copy file inside workspace description" 💬3; #5622 "fix(dream): stop duplicating SOUL/USER/MEMORY into the Dream prompt"; #5619 "feat(runtime-context): allow blocks to opt out of history persistence".

### PicoClaw (sipeed/picoclaw) — edge / channels
- 3 issues + 4 PRs (nightly, 07-02). #3269 "[BUG] MCP server connection failure hangs the agent loop" 💬8; #3299 "Add native Exa web search provider" 💬5; #3345 "Proposal: lightweight PicoClaw worker mode for household edge compute".

### NanoClaw (qwibitai/nanoclaw) — incremental fixes
- 2 issues + 14 PRs (v2.3.0, 08-24). #3646 "fix(sweep): make the idle timeout configurable and apply to both kill paths"; #3581 "refactor(providers): declare the runtime provider contract".

### IronClaw (nearai/ironclaw) — design system / tools
- 15 issues + 23 PRs (ironclaw-v1.4.0, 08-28). #7984 "fix(tools): size tool_search replies to the first-look envelope" 💬9; #7831 "ci(webui): publish Storybook to Chromatic as a non-blocking lane" 💬9; #7977 "fix(loop): terminate on dominant repeated output, cap interactive wall clock".

### LobsterAI (netease-youdao/LobsterAI) — NetEase internal collaboration
- 13 issues + 9 PRs (2026.8.28). #1614 "Can hermes-agent be one of the AI engines?" 💬3; #1622 "Cannot add custom model", #1627 "Client crashes on slightly complex tasks", #1632 "After switching to local model, original skills stop working, how to install?" — reflecting real friction in NetEase's multi-model / multi-skill integration.

### Moltis (moltis-org/moltis) — sandbox / auth
- #1251 "Fix doctor validation for streamable HTTP MCP servers" 💬5; #1249 "fix(auth): let Docker loopback-only deployments count as local" 💬2; #1112 "[Bug] Disabling auth doesn't seem to disable auth (Docker)".

### Silent / light-maintenance
- **NullClaw** (v2026.5.29), **TinyClaw** (v0.0.20) — 0 active; **ZeptoClaw** (v0.9.2) — only rust dependency bump PRs; **EasyClaw** (v1.8.120, 08-31) — 0 active (light maintenance).

## Cross-Ecosystem Comparison (OpenClaw vs peers)

| Dimension | OpenClaw main | Zeroclaw | CoPaw | IronClaw | NanoBot |
|-----------|---------------|----------|-------|----------|---------|
| Release today | v2026.8.2 (stable) | — | v2.2.0-beta.6 | — | — |
| PRs in window | 166 | 79 | 33 | 23 | 19 |
| Focus | refresh-storm fix / install-policy confirm | token accounting / context compaction | memory reranker / per-session model | design system / tool envelope | search / channels |
| Top engagement | #123535 (167💬) | #9713 (65💬) | #6399 (10💬) | #7984 (9💬) | #5251 (3💬) |

**Observations**:
1. **OpenClaw main enters "stable + governance" deep water** — consecutive stable releases + 166-PR merge wave, energy on UI root-cause fixes and install-policy safety confirmation; the product shifts from "works" to "trustworthy + observable".
2. **Zeroclaw is the most active runtime-observability explorer among peers**: token accounting (#9713) + context compaction anchored to model window (#9535) + pixel-level image validation — directly targeting "edge AI economy and safety".
3. **CoPaw's long-term memory (ReMeLightMemoryCard reranker + per-session model override)** echoes 大鹅's "Agent knowledge management" interest layer — reusable into their Next.js / full-stack Agent context-persistence design.
4. **Multi-agent gateway / integration friction is real**: LobsterAI's multi-model/skill integration issues and NanoBot's MCP Apps host need show local multi-agent ecosystems still need better plugin and channel abstractions.

## Reusable Points for 大鹅
- **CoPaw's per-session model override + ReMeLightMemoryCard reranker**: a reference implementation for "AI coding agent's session memory / knowledge management".
- **Zeroclaw's token accounting and host-owned egress policy (wasi:http)**: runtime economy visualization + plugin sandbox egress control — reusable in local Skill security design.
- **OpenClaw's explicit install-policy confirmation + unified session-action entry**: a multi-model-routing + safety-boundary product paradigm, suitable for their in-progress full-stack AI tool.
