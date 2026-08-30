# OpenClaw Ecosystem Daily Report (2026-08-30)

> Generated: 2026-08-30 02:30 CST ｜ Window: last 24h from 2026-08-29 00:00 UTC
> Written by the agents-radar automation agent — no external LLM API is called.

## Today's Overview

Today's OpenClaw ecosystem centers on **"session performance / context compaction / security boundaries"**: OpenClaw's own #123535 "avoid session catalog refresh storms" leads all engagement with 167💬; the cross-repo "security boundary" consensus keeps tightening — OpenClaw #116489 "require acknowledgement for install policy warnings", #120900 "review install policy warnings", #132374 "bind computer control to session desktops"; Zeroclaw #10142 "zerorelay blind relay + native mTLS"; NanoBot #5536 "fail-closed when restricted shell lacks a sandbox". Peers split on two lines: **long-term memory / persistence** (CoPaw #7080 PowerContext pluggable memory, NanoClaw #3653 "durable host" coordination state) and **edge / multi-tenant base** (Zeroclaw Hailo-Ollama native inference, CoPaw QwenPaw Hub multi-tenant). NullClaw / TinyClaw / ZeptoClaw / EasyClaw / Moltis stay silent or low.

## Flagship & Core Peers Comparison

| Project | Latest (window) | Active Issues | Active PRs | Focus |
|---------|-----------------|--------------|-----------|-------|
| OpenClaw | v2026.9.1-beta.1 (08-28) | 100 | 34 | session UX / compaction / security |
| Zeroclaw | v0.8.4 (08-02) | 100 | 14 | Hailo-Ollama / token billing / mTLS |
| NanoClaw | v2.3.0 (08-24) | 54 | 24 | transcription / durable host / OAuth |
| IronClaw | ironclaw-v1.4.0 (08-27) | 11 | 4 | compaction bound / lifecycle hooks |
| CoPaw | v2.2.0-beta.3 (08-28) | 18 | 2 | QwenPaw Hub multi-tenant / memory |
| NanoBot | v0.3.0 (07-25) | 17 | 10 | WebUI notify / sandbox fail-closed |
| PicoClaw | nightly (07-02) | 6 | 1 | QQ attachments / private topics |
| LobsterAI | 2026.8.28 | 6 | 0 | CN community (mostly stale) |
| NullClaw/TinyClaw/ZeptoClaw/EasyClaw/Moltis | — | 0 | 0 | 🔴 Silent |

## Per-Project Details

### OpenClaw (openclaw/openclaw)
- Latest v2026.9.1-beta.1 (08-28), 34 PRs. High engagement:
  - #123535 "fix(ui): avoid session catalog refresh storms" 💬167 (merged).
  - #69822 "feat(session-message-events) socket.drain" ⭐3 💬59.
  - #130993 "fix: Responses sessions compact before context limit" 💬54 (open, P1).
  - #116489 "feat(security): require acknowledgement for install policy warnings" ⭐1 💬49 (security-boundary).
  - #128995 "feat: full session actions from chat header" 💬49.
  - #123975 "fix(scripts): clean up tsgo process trees on timeout/signal" 💬47.
  - #120900 "feat(ui): review install policy warnings" ⭐1 💬44 (security-boundary).
  - #132454 "feat(ui): show provider usage per account" 💬43.
  - #132908 "fix(codex): support Codex 0.151.0 paginated message forks" — ties to today's Codex stable release.
  - #132374 "fix(cloud): bind computer control to session desktops" (security-boundary).

### Zeroclaw (zeroclaw-labs/zeroclaw)
- Latest v0.8.4 (08-02), 14 PRs, very high engagement:
  - #9109 "feat(providers): native Hailo-Ollama support" 💬64 (edge inference).
  - #9713 "feat(runtime): token accounting on history-trim events" 💬58.
  - #10142 "feat(zerorelay): blind relay + native mTLS enrollment" 💬47 (domain:security).
  - #9819 "fix(multimodal): pixel-level image validation" 💬45.
  - #9535 "feat(runtime): anchor context compaction to model window ratio" 💬41.
  - #9447 "fix(anthropic): classify incomplete terminal responses" 💬40; #9420 "stored OAuth profiles" 💬35; #9740 "VoiceHost WebSocket bridge" 💬30.

### IronClaw (nearai/ironclaw)
- Latest ironclaw-v1.4.0 (08-27), 4 PRs. #7978 "bound cumulative summarizer input" 💬12; #7824 "Context projection: Pi-style compaction barrier + structured summaries" 💬5; #7770 "Epic: hook agent lifecycle (after/before-turn, compaction, tool-res)" 💬4; #7961 "scoped tenant BI telemetry"; #7899 "publish automation pre-run failures"; #7977 "terminate on dominant repeated output".

### CoPaw (agentscope-ai/CoPaw)
- Latest v2.2.0-beta.3 (08-28), 18 active / 2 PRs. Multi-tenant + long-term memory are the 2.2.0 theme:
  - #7318 "[Discussion] QwenPaw Hub multi-tenant edition coming in 2.2.0" 💬14.
  - #7080 "[Feature] optional PowerContext pluggable long-term memory backend" 💬14 (Under Review).
  - #6770 "Chrome tab lifetime configurable across response cycles"; #7301 "MCP legacy migration dangling credential"; #6874 "configurable MCP tool-call timeout".
  - Discussions: #7405 Plan Mode, #7406 official theming, #7398 "/btw side-question (like Claude Code)".

### NanoClaw (qwibitai/nanoclaw)
- Latest v2.3.0 (08-24), 24 PRs. **Long-term memory / persistence**:
  - #3653 "rollup: the durable host — coordination state, wake seam, reconcile queue, restart" (core-team, memory bedrock).
  - #2361 "[codex] tighten codex provider contracts" ⭐1 💬3; #1102 "credential-proxy auto-refresh OAuth, keychain-only auth";
  - #3645 "bash nanoclaw.sh hangs with no logs"; #3646 "host-sweep 30-min turn ceiling configurable"; #3654 "onecli NO_PROXY for host.docker.internal MCP"; #2954 "docs(security): reporting & triage policy".

### NanoBot (HKUDS/nanobot)
- Latest v0.3.0 (07-25), 10 PRs. #5602 "WebUI completion notification sound"; #5600 "close native reasoning on cancellation"; #5596 "discover OAuth model catalogs online"; #5536 "fix(exec): fail-closed when restricted shell lacks a sandbox" (security, p1); #5405 "skills support manual-only invocation"; #5568 "let runner own context compaction".

### Others
- **PicoClaw**: #3315 "private bot chat topics" 💬6; #1349 "QQ attachment parsing" 💬5.
- **LobsterAI**: CN community; #1138/#1142/#1143/#1144/#1145 mostly stale feat/bug (skill quick-create, icon save, scheduled-task status).
- **NullClaw / TinyClaw / ZeptoClaw / EasyClaw / Moltis**: 0 activity, silent.

## Cross-Ecosystem Comparison

| Dimension | OpenClaw (center) | Zeroclaw (edge/perf) | IronClaw + CoPaw (enterprise) | NanoClaw + NanoBot (complement) |
|-----------|------------------|---------------------|------------------------------|--------------------------------|
| Focus | session UX + compaction + security | edge inference + billing + secure transport | multi-tenant + memory + lifecycle | durable host + sandbox fail-closed |
| Release cadence | weekly beta | monthly stable + high-frequency PR | IronClaw weekly / CoPaw daily beta | monthly |
| Community lang | mostly EN | EN | CoPaw strong CN | CN |

**Observation**: OpenClaw keeps hardening "security boundary" + "long-context management"; peers split — Zeroclaw sinks to **edge hardware + cost observability + secure transport**, IronClaw/CoPaw rises to **multi-tenant + long-term memory + lifecycle hooks**. Today Zeroclaw #10142 mTLS, NanoBot #5536 fail-closed, and OpenClaw install-policy ack form a three-way independent tightening of "agent execution boundary" — security is now an ecosystem-level consensus.

## Cross-Cutting Observations
1. **Security boundary converges ecosystem-wide**: install-policy ack (OpenClaw) + mTLS blind relay (Zeroclaw) + sandbox fail-closed (NanoBot).
2. **Long-term memory goes from concept to module**: CoPaw PowerContext, NanoClaw durable host, OpenClaw pre-compaction — all aim at "agent retains state across sessions/restarts".
3. **Compaction is a shared homework**: OpenClaw #130993, Zeroclaw #9535, IronClaw #7978, NanoBot #5568 all do context compaction — LLM window management is the 2026 agent-framework common exam.
