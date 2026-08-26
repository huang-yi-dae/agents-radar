# OpenClaw Ecosystem Daily Report 2026-08-26

> Generated: 2026-08-26 02:30 (GMT+8) | Coverage: OpenClaw + 12 peers + Claude Code Skills
> Data source: raw `gh api` pull over the last 24h (window from 2026-08-25T00:00:00Z). No LLM was used.
> This digest is produced by the agents-radar local automation. All summaries, comparisons, and writing are done by the executing agent — no external LLM API was called.

- [OpenClaw](https://github.com/openclaw/openclaw)
- Peers: [NanoBot](https://github.com/HKUDS/nanobot) · [Zeroclaw](https://github.com/zeroclaw-labs/zeroclaw) · [PicoClaw](https://github.com/sipeed/picoclaw) · [NanoClaw](https://github.com/qwibitai/nanoclaw) · [NullClaw](https://github.com/nullclaw/nullclaw) · [IronClaw](https://github.com/nearai/ironclaw) · [LobsterAI](https://github.com/netease-youdao/LobsterAI) · [TinyClaw](https://github.com/TinyAGI/tinyclaw) · [CoPaw](https://github.com/agentscope-ai/CoPaw) · [Moltis](https://github.com/moltis-org/moltis) · [ZeptoClaw](https://github.com/qhkm/zeptoclaw) · [EasyClaw](https://github.com/gaoyangz77/easyclaw)

---

## Ecosystem Overview

# OpenClaw Ecosystem Daily & Cross-Ecosystem Comparison (2026-08-26)

## 1. Main Signals Today

- **OpenClaw is the PR engine**: 58 new PRs (highest across the board), only 3 new issues. Shipped **v2026.8.1-beta.3** (08-24). Top PRs focus on "trust and stability": bind native availability to runtime authority, front-load exec retention-loss disclosure, bound JSON nesting depth (prevent native stack overflow), safe llama-cpp archive extraction, release live backends publish prepared runtimes.
- **A shared architectural direction emerged across the ecosystem: "household edge mesh / opt-in edge workers with signed receipts."** The RFC surfaced simultaneously in **NullClaw** (RuntimeAdapter workers + signed receipts), **IronClaw** (RFC remote edge workers), **NanoClaw** (isolated containers as opt-in household edge workers), and **Zeroclaw** (pull workers + signed receipts edge mesh) — local/edge compute federation is becoming an ecosystem-level consensus.
- **Release-active vs frozen still split**: released today — LobsterAI 2026.8.25, CoPaw v2.1.1-beta.3, NanoClaw v2.3.0, Moltis 20260824.01, EasyClaw v1.8.115; still frozen — TinyClaw (03-26), ZeptoClaw (04-07), NullClaw (05-29), PicoClaw (nightly 07-02).

## 2. Per-Project Activity (last 24h)

| Project | New Issues | New PRs | Recent Release |
|---------|-----------|---------|----------------|
| OpenClaw | 3 | 58 | **v2026.8.1-beta.3 (08-24)** |
| NanoBot | 3 | 18 | v0.3.0 (07-25) |
| Zeroclaw | 5 | 13 | v0.8.4 (08-02) |
| PicoClaw | 1 | 0 | nightly (07-02) |
| NanoClaw | 4 | 26 | **v2.3.0 (08-24)** |
| NullClaw | 1 | 0 | v2026.5.29 (05-29) |
| IronClaw | 25 | 8 | ironclaw-v1.3.0 (08-19) |
| LobsterAI | 1 | 7 | **2026.8.25 (08-25)** |
| TinyClaw | 0 | 0 | v0.0.20 (03-26) |
| CoPaw | 20 | 24 | **v2.1.1-beta.3 (08-25)** |
| Moltis | 0 | 2 | 20260824.01 (08-24) |
| ZeptoClaw | 0 | 0 | v0.9.2 (04-07) |
| EasyClaw | 0 | 0 | v1.8.115 (08-25) |

## 3. Highlights

### OpenClaw (v2026.8.1-beta.3)
- 58 PRs. "Trust" theme stands out: `fix(auth)` bind native availability to runtime authority, `fix(agents)` front-load exec retention-loss disclosure, JSON nesting depth bound to prevent stack overflow, `fix(llama-cpp)` safe extraction of managed release archives, `fix(config)` release live backends publish prepared runtimes.
- 3 issues: Compaction summarization feeds raw thinking blocks to the provider (Anthropic-related), Codex Computer Use fails after managed marketplace source upgrade.

### NanoClaw (v2.3.0)
- 26 PRs. Fix blind agent-scope prompt, compose inline every instruction source into one project document, wait for configured MCP startup, codex refactor keeps the spec and drops the duplicated composer, runner lease-id claimants + restart-overlap protection + session claims fence.

### CoPaw (v2.1.1-beta.3)
- 24 PRs + 20 issues. Targeted integration coverage expansion, console unread indicator when session task finishes, token-usage restores legacy model names from colon keys. Bugs: Tauri bundle ships an OpenSSL 3.0.x-era TLS stack, QQ restart loses last chat memory, OpenAI Responses multi-turn fails with 400.

### Zeroclaw (v0.8.4)
- 13 PRs + 5 issues. **Dense security fixes**: git operations honor allowed roots, AuditLogger advances hash-chain state before the write (poisoning bug), tool error path discards detailed error body, CodeQL ci aligned to v4. Also Mattermost approval prompts, runtime exposes shell profile.

### NanoBot (v0.3.0)
- 18 PRs. Add AnySearch as a key-optional anonymous-quota web search provider, stabilize Codex prompt cache routing, telegram streaming preview and message attribution, keep gateway event loop responsive.

### IronClaw (ironclaw-v1.3.0)
- 25 issues + 8 PRs. Restore device-link guidance, webui localization and Notification Center loading shell, agent-loop deferred tool found 15x but never invoked (123s run bug), RFC remote edge workers, retire app.css Tailwind colour-alias compat layer before the WS3b reskin.

### LobsterAI (2026.8.25)
- 7 PRs. Plan model catalog, artifacts distinguish web vs local-service preview, sidebar login promo fade-out, library background-refresh flicker fix.

### Moltis (20260824.01)
- 2 PRs. Fastmail MCP OAuth scope registration, Brave search parameter validation.

## 4. Cross-Ecosystem Shared Signals

**Household edge mesh / opt-in edge workers** is today's most notable cross-repo consensus: NullClaw, IronClaw, NanoClaw, and Zeroclaw each proposed or implemented "RuntimeAdapter / isolated containers as opt-in household edge workers with signed receipts." This hints the OpenClaw ecosystem is evolving from a "monolithic agent runtime" toward a "federatable local compute mesh" — a counterpoint to centralized cloud inference, and aligned with the privacy / offline-first narrative.

**Codex cross-source linkage**: OpenClaw's "Codex Computer Use fails after upgrade" issue mirrors HN's "OpenAI restores Codex 5-hour limits for ChatGPT Plus" — Codex desktop / computer-use remains an ecosystem focal point.
