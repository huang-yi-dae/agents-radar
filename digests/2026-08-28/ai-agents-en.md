# OpenClaw Ecosystem Daily Report (2026-08-28)

> Generated: 2026-08-28 09:52 CST ｜ Data window: since 2026-08-27 00:00 UTC (~24h)
> Written by the agents-radar automation agent without any external LLM API call.

## Overview

OpenClaw itself stays flagship-active with **61 PRs / 11 issues**. CoPaw, IronClaw, Zeroclaw and NanoClaw form a second tier (29–36 PRs) — a live "conversational agent runtime" band; NullClaw / TinyClaw / ZeptoClaw / Moltis / EasyClaw / PicoClaw are largely silent. DeepSeek Harness is newly tracked in the CLI report; this ecosystem scope remains OpenClaw + 12 peers.

## OpenClaw core (openclaw/openclaw)

- **Releases**: v2026.8.1-beta.3 (08-24) + beta.2 (08-15) prereleases.
- **Key PRs**:
  - #128995 full session actions from chat header (49💬, most-discussed)
  - #130993 Responses sessions compact before hitting context limit
  - #130989 Slack: deliver TTS voice notes via captioned media upload
  - #130962 backup: release audit lease before sqlite snapshot
  - #131267 iOS: complete QR pairing in one step
- **Key Issues (mostly robustness)**:
  - #131340 [Bug] Code Mode mutation recovery lacks a canonical effect-provenance contract
  - #131323 Git checkout progress floods worktree creation errors
  - #131303 Automatic session titles answer file requests instead of naming them
  - #131374 Silent cron heartbeat fails when its transient base session has no durability

## Peers

| Peer | Latest | PRs | Issues | Highlights |
|------|--------|-----|--------|-----------|
| NanoBot (HKUDS) | v0.3.0 (07-25) | 26 | 2 | pluggable recall backend, explicit fallback, MCP OAuth auto-refresh |
| Zeroclaw (zeroclaw-labs) | v0.8.4 (08-02) | 36 | 2 | Serply web search, persistent session prompt attachments, bounded delegate FS |
| NanoClaw (qwibitai) | v2.3.0 (08-24) | 29 | 9 | codex / opencode provider contracts, core-owned provider instructions |
| IronClaw (nearai) | v1.4.0-rc.1 (08-27) | 32 | 30 | persistent user sandbox executor (12💬), Gmail semantic output |
| CoPaw (agentscope-ai) | v2.2.0-beta.1 (08-27) | 34 | 16 | QwenPaw Hub multi-tenant coming, token-usage prompt cache observability |
| LobsterAI (netease-youdao) | 2026.8.26 (08-27) | 9 | 2 | model collapse, silent installer banner, library thumbnail fix |
| PicoClaw (sipeed) | v0.3.1 (06-30) | 1 | 1 | fix laggy interface |
| Moltis (moltis-org) | 20260827.01 (08-27) | 0 | 0 | daily tag, no PR |
| EasyClaw (gaoyangz77) | v1.8.117 (08-26) | 0 | 0 | silent |
| ZeptoClaw (qhkm) | v0.9.2 (04-07) | 0 | 0 | silent |
| NullClaw (nullclaw) | v2026.5.29 (05-29) | 0 | 0 | silent |
| TinyClaw (TinyAGI) | v0.0.20 (03-26) | 0 | 0 | silent |

## Cross-ecosystem observations

1. **Center holds**: OpenClaw's 61 PRs ≈ 1.7× the top peer (Zeroclaw 36) — still the de-facto hub.
2. **Active tier adds enterprise / multi-tenant muscle**: CoPaw's QwenPaw Hub, IronClaw's persistent sandbox executor, NanoClaw's unified provider contracts — conversational agents are moving from personal toy to team substrate.
3. **Silent tier at marginalization risk**: NullClaw / TinyClaw / ZeptoClaw have had no commits for weeks; Moltis / EasyClaw only tag releases. Without renewed activity they risk dropping out of the ecosystem.
