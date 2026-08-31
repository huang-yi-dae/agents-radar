# OpenClaw Ecosystem Daily Report (2026-08-31)

> Generated: 2026-08-31 02:30 CST ｜ Window: last 24h from 2026-08-30 00:00 UTC
> Written by the agents-radar automation agent — no external LLM API is called.
> Sources: OpenClaw main repo + 12 peer projects (NanoBot / Zeroclaw / PicoClaw / NanoClaw / NullClaw / IronClaw / LobsterAI / TinyClaw / CoPaw / Moltis / ZeptoClaw / EasyClaw).
> Note: "Active Issues / PRs" = items created or updated in the 24h window.

## Today's Overview

The headline event today is **OpenClaw main repo shipping stable `v2026.8.1` (08-31)**, ending the prior beta cadence; the same day a merge surge hit — **45 PRs, with the session-catalog refresh storm (#123535, 167💬) as the top-commented item overall**. The community thread centers on "**multi-account provider usage transparency + install-policy safety acknowledgement**" (#132454 / #132453 both expose per-account provider usage; #116489 / #120900 enforce install-policy warning acknowledgement). On the peer side, **Zeroclaw leads the security/edge-compute line with native Hailo-Ollama support (#9109, 66💬) and zerorelay blind-relay + native mTLS enrollment (#10142, 49💬)**; CoPaw focuses on long-term memory (ReMeLightMemoryCard reranker panel) and workspace-scoped preloading; Moltis and EasyClaw shipped on the same day. NullClaw / TinyClaw / ZeptoClaw remain silent.

## OpenClaw Main Repo (openclaw/openclaw)

- **Release**: 🎉 **v2026.8.1 (2026-08-31, stable)** — first stable-channel version after the 08-29 beta.1.
- **45 PRs + 4 issues**, high-engagement PRs:
  - 🔥 #123535 "fix(ui): avoid session catalog refresh storms" 💬167 — top comment overall; root-cause fix for UI-jank from high-frequency refresh;
  - #132454 "feat(ui): show provider usage per account" 💬66; #132453 "feat(gateway): expose per-account provider usage" 💬42 — **multi-account usage transparency** dual-track;
  - #130993 "fix: Responses sessions compact before reaching context limit" 💬54;
  - #116489 "feat(security): require acknowledgement for install policy warnings" ⭐1 💬49; #120900 "feat(ui): review install policy warnings" 💬44 — **security-boundary acknowledgement**;
  - #128995 "feat: make full session actions available from chat header" 💬49; #123975 "fix(scripts): clean up tsgo process trees on timeout/signal" 💬47.

## Peer Project Activity

### Zeroclaw (zeroclaw-labs/zeroclaw) — security / edge compute lead
- 8 issues + 17 PRs (v0.8.4, 08-02). High engagement:
  - #9109 "feat(providers): add native Hailo-Ollama support" 💬66 — push Ollama inference down to the Hailo accelerator; edge AI compute;
  - #10142 "feat(zerorelay): secure transport with blind relay and native mTLS enrollment" 💬49 (high-risk, needs-author-action);
  - #9535 "feat(runtime): anchor context compaction to model window ratio" 💬44;
  - #9420 "fix(anthropic): support stored OAuth profiles" 💬36; #9740 "feat(channels): add VoiceHost WebSocket bridge" 💬33;
  - #9582 "feat(plugins): enforce a host-owned egress policy on plugin wasi:http" 💬26 (security).

### CoPaw (agentscope-ai/CoPaw) — long-term memory / workspace preload
- 15 issues + 13 PRs (v2.2.0-beta.3, 08-28).
  - #7298 "Desktop/Docker bundles ship OpenSSL 3.0.x-era TLS stack (Python 3.11)" 💬9 (compat bug);
  - #6399 "feat: add reranker UI config panel to ReMeLightMemoryCard" 💬9 (long-term-memory retrieval boost);
  - #7183 "feat(skills): add workspace-scoped preload configuration" 💬7; #7420 "Tool results lost to agent + same command re-dispatched" 💬7; #7377 "Agent Loop mode config not persisted across task runs" 💬5.

### IronClaw (nearai/ironclaw) — design system / model-capability discovery
- 9 PRs (ironclaw-v1.4.0, 08-27). #7831 "Design System Phase 3a foundation — Chromatic lane + missing token axes" 💬7; #7997 "fix(loop): terminate on dominant repeated output, cap interactive wall clock"; #7998 "feat(llm): preserve NEAR AI model capabilities through discovery"; #7992 "ci: unify bounded integration execution".

### NanoBot (HKUDS/nanobot) — search / channel expansion
- 16 PRs (v0.3.0, 07-25). #5234 "feat(agent): integrate mst-python as a metasearch provider" 💬7; #5505 "Add AnySearch as key-optional anonymous-quota web search provider" 💬7; #5531 "Feishu channel should merge multi-turn replies into one streaming card"; #5580 "fix(session): move persistence off event loop".

### NanoClaw (qwibitai/nanoclaw) — incremental fixes
- 14 PRs + 3 issues (v2.3.0, 08-24). #3505 "fix: route attachments through selected mailbox mounts"; #2301 "feat(add-github): polling mode, safe OneCLI secret merge"; #2317 "feat(skills): add /add-voice-transcription-free-whisper skill"; #3676 "feat(skills): deterministic apply directives".

### LobsterAI (netease-youdao/LobsterAI) — NetEase internal coexistence
- 14 PRs + 1 issue (2026.8.28). #1698 "LobsterAI running + installing 智企帝王蟹 triggers gateway port conflict and process contention" 💬4 — a port conflict when two NetEase AI products coexist on one machine, a reminder that multi-agent gateways need explicit port planning.
- Rest are mostly CI dependency bumps (trufflehog / actions/stale / checkout).

### Moltis (moltis-org/moltis) — shipped today
- 🎉 **RELEASE 20260830.01 (2026-08-31)**. #1247 "fix(sandbox): drop DMI sysfs masks on arm64 Docker daemons" ⭐3 💬2; #1248 "fix(exec): honor explicit null node selection"; #1085 "Docker sandbox fails on arm64: /sys/class/dmi read-only mount".

### EasyClaw (gaoyangz77/easyclaw) — shipped today
- 🎉 **RELEASE v1.8.119 (2026-08-31)**. 0 active in window (lightweight maintenance).

### Silent projects
- **NullClaw** (v2026.5.29) only 1 docker deps-bump PR; **TinyClaw** (v0.0.20), **ZeptoClaw** (v0.9.2) 0 active in window.
- **PicoClaw** (nightly 07-02): #3222 "refactor(deltachat): cleanup -200LOC" 💬18; #3351 "auto-compaction physically deletes session raw records, no recovery after amnesia".

## Cross-Ecosystem Comparison (OpenClaw vs peers)

| Dimension | OpenClaw main | Zeroclaw | CoPaw | IronClaw | NanoBot |
|-----------|--------------|----------|-------|----------|---------|
| Release today | v2026.8.1 (stable) | — | — | — | — |
| PRs in window | 45 | 17 | 13 | 9 | 16 |
| Focus | multi-account usage / safety ack | edge compute / secure transport | long-term memory / preload | design system / model caps | search / channels |
| Top engagement | #123535 (167💬) | #9109 (66💬) | #7298 (9💬) | #7831 (7💬) | #5234 (7💬) |

**Observations**:
1. **OpenClaw main enters a "stable + governance" phase** — after the stable release, effort shifts to UI-jank fixes, multi-account usage transparency, and install-policy safety acknowledgement: the center of gravity moves from "runs" to "trustworthy + observable".
2. **Zeroclaw is the most active security/edge-compute explorer among peers**: Hailo-Ollama (on-device NPU) + zerorelay blind relay + native mTLS directly answers the "home/edge AI mesh" privacy-and-compute demand.
3. **CoPaw's long-term memory (ReMeLightMemoryCard + reranker) and workspace preload** resonate with the "Agent knowledge management" interest layer — a reusable reference for session-memory / knowledge-persistence in his Next.js / full-stack work.
4. **Same-machine multi-agent gateway conflict is now a real pain point**: LobsterAI vs "帝王蟹" port collision signals that running multiple agent gateways locally needs explicit port planning.

## Reusable points for 大鹅 (Big Goose)
- **CoPaw workspace-scoped preload + ReMeLightMemoryCard reranker**: a reference implementation for "conversation memory / knowledge management of an AI coding agent".
- **Zeroclaw host-owned egress policy (wasi:http)**: plugin-sandbox egress-control thinking, borrowable for local Skill security design.
- **OpenClaw per-account provider usage**: a product pattern for multi-model routing + usage observability, useful for his full-stack AI tools.
