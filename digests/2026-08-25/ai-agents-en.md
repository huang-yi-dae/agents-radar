# OpenClaw Ecosystem Daily Community Report 2026-08-25

> Generated: 2026-08-25 02:30 (GMT+8) | Coverage: OpenClaw + 12 peer projects
> Data source: raw `gh api` pull over the last 24h (window from 2026-08-24T00:00:00Z); no LLM used
> This report is produced by the agents-radar local automation. All summaries, comparisons, and writing were done by the executing agent — no external LLM API was called.

- [OpenClaw](https://github.com/openclaw/openclaw)
- [NanoBot](https://github.com/HKUDS/nanobot)
- [Zeroclaw](https://github.com/zeroclaw-labs/zeroclaw)
- [PicoClaw](https://github.com/sipeed/picoclaw)
- [NanoClaw](https://github.com/qwibitai/nanoclaw)
- [NullClaw](https://github.com/nullclaw/nullclaw)
- [IronClaw](https://github.com/nearai/ironclaw)
- [LobsterAI](https://github.com/netease-youdao/LobsterAI)
- [TinyClaw](https://github.com/TinyAGI/tinyclaw)
- [CoPaw](https://github.com/agentscope-ai/CoPaw)
- [Moltis](https://github.com/moltis-org/moltis)
- [ZeptoClaw](https://github.com/qhkm/zeptoclaw)
- [EasyClaw](https://github.com/gaoyangz77/easyclaw)

---

## Cross-Ecosystem Comparison

# OpenClaw Cross-Ecosystem Comparison Report (2026-08-25)

## 1. Ecosystem Overview

Today is a **"concentrated release day"** for the OpenClaw ecosystem — OpenClaw itself (v2026.8.1-beta.3, 08-24), CoPaw (v2.1.1-beta.3, 08-25), NanoClaw (v2.3.0, 08-24), LobsterAI (2026.8.25), and EasyClaw (v1.8.115, 08-25) **all shipped within 24h**. Activity stays strongly polarized: the leaders are OpenClaw (39 PRs), NanoClaw (34 PRs), CoPaw (33 PRs), IronClaw (16 PRs), Zeroclaw (15 PRs); while PicoClaw (0/0), TinyClaw (0/0), ZeptoClaw (1 issue / 0 PR), NullClaw (2 issue / 0 PR), and EasyClaw (0/0) keep sliding toward de-facto abandonment or release-only pipelines.

The hidden through-line is **"provider contract drift" becoming a shared tax**: OpenClaw #129355 "current-main Claude auth contract drift breaks repo CI", NanoClaw #3533 "fix(opencode): preserve model/runtime contracts", CoPaw #7277 "refresh Aliyun/Kimi model catalogs" — **every time an upstream model/provider changes, every wrapper pays sync tax**. This echoes the CLI-side Skills security/contract fixes and confirms the whole field is cramming for "trustworthy execution".

## 2. Per-Project Activity (last 24h)

| Project | Active Issues (new) | PRs (new) | Latest Release | Status |
|------|-------------------|-----------|-------------|---------|
| **OpenClaw** | 100+ (9) | 39 (39) | **v2026.8.1-beta.3 (08-24)** | High-intensity polish + release |
| **NanoClaw** | 68 (5) | **34 (34)** | **v2.3.0 (08-24)** | Release + provider catch-up |
| **CoPaw** | 100+ (22) | 33 (33) | **v2.1.1-beta.3 (08-25)** | Release + QwenPaw verification |
| **IronClaw** | 89 (29) | 16 (16) | ironclaw-v1.3.0 (08-19) | WebUI v2 refactor |
| **Zeroclaw** | 100+ (4) | 15 (15) | v0.8.4 (08-02) | Security/gateway push |
| Moltis | 24 (1) | 7 (7) | **20260824.01 (08-24)** | Release + OAuth fill-in |
| NanoBot | 54 (10) | 27 (27) | v0.3.0 (07-25) | WebUI/TUI polish |
| LobsterAI | 25 (1) | 16 (16) | **2026.8.25** | Released today, UI/lib polish |
| PicoClaw | 6 (0) | 0 (0) | nightly (07-02) | Silent |
| NullClaw | 3 (2) | 0 (0) | v2026.5.29 (05-29) | Half-abandoned |
| TinyClaw | 0 (0) | 0 (0) | v0.0.20 (03-26) | Abandoned |
| ZeptoClaw | 1 (1) | 0 (0) | v0.9.2 (04-07) | Abandoned |
| EasyClaw | 0 (0) | 0 (0) | **v1.8.115 (08-25)** | Release-only pipeline |

> Reading note: OpenClaw / Zeroclaw / CoPaw hit the 100-issue cap, so the "new" column is shown. EasyClaw shipped v1.8.115 today with 0 issues/PRs — **a pure release pipeline, no public collaboration**.

## 3. Shared Functional Directions

- **"Provider contract drift" is now cross-repo shared debt**: OpenClaw #129355 (Claude auth drift breaks CI), NanoClaw #3533 (preserve opencode model/runtime contracts), #3525 (fix blind agent-scope prompt + OneCLI credential step), CoPaw #7277 (refresh Aliyun/Kimi catalogs) — every upstream change forces wrappers to pay tax. **The trust question is sinking from "is the model smart enough" to "is the contract still valid"**.
- **Security / trustworthy execution is spreading wide**: OpenClaw #129316 "make gateway restart recovery state authoritative", Zeroclaw #10337 "git ops honor allowed roots", NanoBot #5536 "fail closed when restricted shell lacks a sandbox", Moltis #1244 "Fix Fastmail MCP OAuth scope registration", #1240 "xAI Grok subscription OAuth" — **making "who can do what, how credentials stay safe" a first-class citizen**, mirroring the CLI-side Skills security PRs.
- **Memory / state boundaries keep tightening**: OpenClaw #20695 "Memory Megathread" still tops the repo at 162👍/137💬; Moltis #1236 "bound local embedding batches", CoPaw #7296 "OpenAI Responses multi-turn 400" — **memory/state controllability is unfinished foundational infrastructure**.
- **Persistent session / PTY architecture is heating up**: OpenClaw #129120 "reject empty sessions_search query", NanoBot #5537 "persist session focus across turns", CoPaw #7294 "opt-in image resizing by pixel limit" — projects treat "session/media state controllability" as an experience differentiator.

## 4. Differentiated Positioning

- **OpenClaw (core)**: after beta.3 the focus is "reliability fixes". New PRs are all low-level hardening — #129374 "isolate native CLI availability resolution", #129363 "skip emit() when no handlers", #128886 "code-mode dead-ends on backgrounded shell sessionId" fix, #129365 "streaming reply no longer builds extension context", #129316 "gateway restart recovery state authoritative". New issue #129355 "Claude auth contract drift breaks CI" is the day's most real pain. Still **the most complete multi-surface Agent OS**, but "message/tool reliability + upstream contracts" is its long-term debt.
- **NanoClaw**: v2.3.0 (34 PRs loaded) pushes "multi-surface access + driver catch-up" — #3533 fix opencode model/runtime contracts, #3525 fix blind agent-scope prompt + OneCLI credential, #3523 merge main into providers, #3507 add Mattermost install skill, #3532 "add-* per-agent scoping misses later agents". Issue #3535 "add-vercel per-session skill copies block spawn-time symlink sync" exposes scaffolding debt under rapid expansion. Positioning: **provider-breadth-driven rapid-expansion camp**.
- **CoPaw**: shipped v2.1.1-beta.3 today (33 PRs) with同步 high problem density — #7296 "OpenAI Responses multi-turn 400 'Referenced reasoning'", #7295 "QwenPaw v2.1.1-beta.3 install verification", #7262 "side menu unresponsive". PRs #7294 "opt-in image resize by pixel", #7293 "split CI tests into 3 parallel shards", #7292 "+19 test files +5.02pp coverage". Positioning: **Chinese-community Qwen-centric multi-agent workbench**, fast growth with同步 accumulating stability debt.
- **IronClaw**: post-v1.3.0 (08-19) into WebUI v2 refactor rhythm — #7884 "unlock stuck threads with wall-clock occupancy + honest queued-busy copy", #7846 "retire legacy approval fallback", #7883 "loading shell while Notification Center loads", #7881 "replace legacy Extensions panels with shared Panel". Issues #7880/#7879 are the matching UI migrations. Positioning: **NEAR / product-feedback-driven mature branch** that treats "breaks on first use" as the #1 bug.
- **Zeroclaw**: 15 new PRs centered on "runtime / tool security" — #10337 "git ops honor allowed roots", #10354 "expose shell profile in status", #10351 "enforce execution-tree iteration budgets", #10348 "measure affected Windows tests on PRs", #10335 "gate root schemars behind schema-export". Positioning: **the Claw branch that weights "runtime invariants and budgets" most**.
- **Moltis**: post-20260824.01, 7 PRs are all boundary/OAuth fill-ins — #1244 Fastmail MCP OAuth scope, #1240 xAI Grok subscription OAuth, #1237 Apple container identifier 64 chars, #1238 shared Slack channel config tool, #1243 bound Apple container identifiers. Issue #1239 "add xAI Grok subscription OAuth" was implemented the same day. Positioning: **small-but-steady "boundary-restraint" camp**.
- **NanoBot**: pure PR-driven after v0.3.0 (07-25) — #5537 persist session focus across turns, #5536 fail-closed on missing sandbox, #5535 retry MCP readiness before turns, #5534 skill-reference autocomplete, #5531 wait for background subagents only at turn exit. Positioning: **HKUDS academic multi-agent workbench**, leaning into observability and access breadth.
- **LobsterAI**: shipped 2026.8.25 today (16 PRs), all UI/lib polish — #2535 "plan model catalog", #2533 "distinguish web vs local-service preview", #2532 "fade out login promo tip", #2531 "fix local artifact refresh flicker", #2529 "improve library analytics + publish attribution". NetEase Youdao-backed, steady but low voice.
- **PicoClaw / NullClaw / TinyClaw / ZeptoClaw / EasyClaw**: PicoClaw 0 activity (nightly 07-02); NullClaw 2 issues / 0 PRs (no release since 05-29); TinyClaw all 0 (03-26); ZeptoClaw 1 issue (REPL UX hardening); EasyClaw shipped v1.8.115 today but 0 issues/PRs — **all five are de-facto abandoned or release-only**.
