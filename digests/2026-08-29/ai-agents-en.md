# OpenClaw Ecosystem Daily Report (2026-08-29)

> Generated: 2026-08-29 09:43 CST ｜ Data window: since 2026-08-28 00:00 UTC (last 24h)
> Written by the agents-radar automation agent without calling any external LLM API.

## Today's Overview

The OpenClaw ecosystem today centers on **"security hardening + session UX + long-term memory/sandbox"**: OpenClaw itself shipped v2026.9.1-beta.1, with 75 PRs dominated by security (install-policy acknowledgement, Responses session compaction) and Web-UI session operations; Zeroclaw leads the peers with 87 PRs, focused on native Hailo-Ollama inference, token accounting, and mTLS relay; IronClaw shipped v1.4.0 and pushed a "persistent user sandbox executor"; CoPaw pushed QwenPaw Hub multi-tenancy and a pluggable PowerContext long-term memory. The overall arc moves from "personal toy" toward a "team / multi-tenant substrate." NullClaw / TinyClaw / ZeptoClaw remain silent; PicoClaw has only 3 activities.

## Flagship & Core Peer Comparison

| Project | Latest (in window) | New Issues | New PRs | Focus |
|---------|-------------------|-----------|---------|-------|
| OpenClaw | v2026.9.1-beta.1 (08-28) | 25 | 75 | Security confirm / session UX / compaction |
| Zeroclaw | v0.8.4 (08-02) | 13 | 87 | Hailo-Ollama / token billing / mTLS |
| NanoClaw | v2.3.0 (08-24) | 2 | 76 | Voice transcription V2 / security fix |
| IronClaw | ironclaw-v1.4.0 (08-27) | 11 | 30 | Persistent user sandbox / compaction bound |
| CoPaw | v2.2.0-beta.3 (08-28) | 57 | 43 | QwenPaw Hub multi-tenant / long-term memory |
| NanoBot | v0.3.0 (07-25) | 7 | 23 | WebUI MCP Apps / session persistence |
| PicoClaw | nightly (07-02) | 1 | 2 | QQ attachment parsing |
| LobsterAI | 2026.8.28 | 5 | 12 | Chinese community / stability |
| Moltis | 20260827.01 | 1 | 0 | Sandbox |
| EasyClaw | v1.8.118 (08-28) | 0 | 0 | Silent release |
| NullClaw / TinyClaw / ZeptoClaw | — | 0 | 0 | 🔴 Silent |

## Per-Project Details

### OpenClaw (openclaw/openclaw)
- **Release**: v2026.9.1-beta.1 (08-28) + v2026.8.1-beta.3 (08-24).
- **75 PRs**, high-engagement:
  - #123535 "fix(ui): avoid session catalog refresh storms" 💬167 (merged) — perf/availability.
  - #116489 "feat(security): require acknowledgement for install policy warnings" 💬49 (security-boundary).
  - #128995 "feat: make full session actions available from chat header" 💬49.
  - #130993 "fix: Responses sessions compact before reaching context limit" 💬46 (**open, P1**) — context management.
  - #120900 "feat(ui): review install policy warnings" 💬44 (security-boundary).

### Zeroclaw (zeroclaw-labs/zeroclaw)
- Latest v0.8.4 (08-02), but **87 PRs, most active in ecosystem**:
  - #9109 "feat(providers): add native Hailo-Ollama support" 💬61 — edge AI inference.
  - #9713 "feat(runtime): expose token accounting on history-trim events" 💬52.
  - #10142 "feat(zerorelay): secure transport with blind relay and native mTLS enrollment" 💬44.
  - #8561 "feat(channels/telegram): add multi_message streaming mode" 💬41.
  - #9535 "feat(runtime): anchor context compaction to model window ratio" 💬37.

### IronClaw (nearai/ironclaw)
- **Release**: ironclaw-v1.4.0 (08-27) + rc.1.
- 41 activities; #7908 "feat(loop): spike canonical executor in persistent user sandbox" 💬14 — **persistent sandbox** direction; #7978 "fix(compaction): bound cumulative summarizer input" 💬11; #7891 "unprojected capability payloads + blind 24 KiB head-slice cost 14.3s" perf.

### CoPaw (agentscope-ai/CoPaw)
- **Release**: v2.2.0-beta.3 (08-28).
- 57 issues / 43 PRs. **Multi-tenancy + long-term memory** is the 2.2.0 theme:
  - #7318 "[Discussion] QwenPaw Hub, the multi-tenant edition, is coming in 2.2.0: what should we build" 💬12.
  - #7080 "[Feature] Add optional PowerContext pluggable long-term memory backend" 💬12.
  - #7298 "Desktop and Docker bundles ship an OpenSSL 3.0.x-era TLS stack (Python 3.11) — carrier DPI interference" bug.
  - #5992 "Add per-session model overrides".

### NanoClaw (qwibitai/nanoclaw)
- Latest v2.3.0 (08-24), 76 PRs. #2003 "feat(skill): voice transcription V2 — container-side, sovereign by default"; #216 "security: fix secret sanitization bypass via /proc and Read tool" (merged).

### NanoBot (HKUDS/nanobot)
- Latest v0.3.0 (07-25), 23 PRs. #4346 "fix(providers): mark stripped images as unviewable instead of leaking the path"; #5560 "feat(cli): make nanobot the default agent command"; #5251 "Feature: Add MCP Apps host support to the WebUI".

### Others
- **PicoClaw**: #1349 "feat(qq): support parsing and replying to more attachment types" (merged); #3342 "Opt-in 'after-turn' steering mode".
- **LobsterAI**: Chinese-community oriented — #2489 "快更新 v4pro", #2536 "微信群已满"; code-side #1153 fixes Gemini /v1 URL concatenation.
- **Moltis**: #1246 "can't run on sandbox after a node is added".
- **EasyClaw**: v1.8.118 silent release (TK Copilot), issues disabled.
- **NullClaw / TinyClaw / ZeptoClaw**: 0 activity in-window, silent.

## Cross-Ecosystem Comparison

| Dimension | OpenClaw (center) | Zeroclaw (edge/perf) | IronClaw + CoPaw (enterprise) | NanoClaw + NanoBot (capability) |
|-----------|------------------|---------------------|-------------------------------|-------------------------------|
| Current focus | Security + session UX | Edge inference + billing + transport security | Multi-tenant + long-term memory + persistent sandbox | Voice transcription + WebUI MCP |
| Release cadence | Weekly beta | Monthly stable + high-freq PR | IronClaw weekly / CoPaw daily beta | Monthly |
| Community language | Mostly English | English | CoPaw strong Chinese community | Chinese |

**Observation**: OpenClaw, as the ecosystem center, keeps reinforcing "security boundaries" and "long-context management"; the surrounding projects diverge on two axes — Zeroclaw sinks toward **edge hardware + cost observability**, while IronClaw/CoPaw floats up toward **multi-tenancy + long-term memory + persistent sandbox**. This maps directly onto the "Agent knowledge management" and "AGI infrastructure" themes: long-term memory and persistent sandbox are becoming the two cornerstones of long-running agents.

## Cross-Cutting Observations
1. **Security is becoming an ecosystem consensus**: OpenClaw's install-policy confirmation + Zeroclaw's mTLS relay + NanoClaw's secret sanitization — three independent projects simultaneously hardening the "agent execution boundary."
2. **Long-term memory + persistent sandbox is the next battlefield**: CoPaw PowerContext, IronClaw persistent sandbox, and Qwen workspace memory advance in parallel, all targeting the core problem of "agents retaining state across sessions/restarts."
3. **Domestic / Chinese-community voice is rising**: CoPaw Chinese discussions, LobsterAI Chinese issues, and EasyClaw (TK Copilot) are all active in Chinese-language contexts.
