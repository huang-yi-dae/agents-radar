# AI CLI Tools Daily Community Report 2026-08-25

> Generated: 2026-08-25 02:30 (GMT+8) | Coverage: 7 CLIs + Claude Code Skills
> Data source: raw `gh api` pull over the last 24h (window from 2026-08-24T00:00:00Z); no LLM used
> This report is produced by the agents-radar local automation. All summaries, comparisons, and writing were done by the executing agent — no external LLM API was called.

- [Claude Code](https://github.com/anthropics/claude-code)
- [OpenAI Codex](https://github.com/openai/codex)
- [Gemini CLI](https://github.com/google-gemini/gemini-cli)
- [GitHub Copilot CLI](https://github.com/github/copilot-cli)
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-cli)
- [OpenCode](https://github.com/anomalyco/opencode)
- [Qwen Code](https://github.com/QwenLM/qwen-code)
- [Claude Code Skills](https://github.com/anthropics/skills)

---

## Cross-Comparison

# AI CLI Tools Cross-Comparison Report (2026-08-25)

## 1. Ecosystem Overview

The most notable pattern today is not a single feature but the **widening gap between the "daily-release tier" and the "frozen tier"**:

- **Today's shippers**: Claude Code **v2.1.245**, Codex **rust-v0.150.0-alpha.9** (and alpha.8), Gemini CLI **v0.57.0-preview.1** + nightly, OpenCode **v1.18.23**, Qwen Code **nightly.20260825**, EasyClaw **v1.8.115**, LobsterAI **2026.8.25** all shipped on 08-25 or the day before — active projects have made "daily release" the default cadence.
- **Frozen tier**: Copilot CLI is stuck at **v1.0.81-9 (08-14, 11 days)**, Kimi at **1.49.0 (07-16, 40 days)**, PicoClaw nightly (07-02), TinyClaw v0.0.20 (03-26), ZeptoClaw v0.9.2 (04-07) — their "silence" has become structural.

A second signal: **the "PR factory" tier has hardened**. OpenCode opened **39 new PRs** today and Qwen Code **48**, the two external-contribution engines; Codex (9 PRs) and the agent-side CoPaw (33) / NanoClaw (34) follow. Claude Code opened only 3 new issues and 0 PRs (no external PRs accepted); its high-reaction thread (#77136 on output tone, 458👍) is still warm but got no new fuel today — **attention is concentrating on the "code-contribution" end rather than the "discussion" end**.

Security governance keeps sinking from "paper promises" to "execution-layer trust": Skills' 7 new PRs today are almost all security/governance (HOL Guard security skill, comprehensive security fixes, run_eval path-traversal fix); Codex's Windows sandbox/exec regressions, NanoClaw's credential-step fix, and Zeroclaw's git allowed-roots fix belong to the same proposition.

## 2. Per-Tool Activity (last 24h)

| Tool | Active Issues (new) | PRs (new) | Recent Releases |
|------|-------------------|-----------|----------------|
| Claude Code | 100+ (3 new) | 0 (external PRs not accepted) | **v2.1.245 (08-25)**, v2.1.241 (08-23) |
| OpenAI Codex | 100+ (36 new) | 9 (new) | **rust-v0.150.0-alpha.9 (08-25)**, alpha.8 (08-24), v0.149.1 (08-23 stable) |
| Gemini CLI | 100+ (0 new) | 0 (new) | v0.57.0-preview.1 (08-24), v0.56.0-nightly.20260825 |
| GitHub Copilot CLI | 59 (23 new) | 0 (new) | v1.0.81-9 (08-14, **11 days since last release**) |
| Kimi Code CLI | 3 (0 new) | 0 | 1.49.0 (07-16, **40 days since last release**) |
| OpenCode | 100+ (34 new) | **39 (new)** | **v1.18.23 (08-25)**, v1.18.22 (08-24) |
| Qwen Code | 100+ (7 new) | **48 (new)** | v0.22.0-nightly.20260825 |
| Claude Code Skills | 20 (2 new) | 7 (new) | — |

> Reading note: Claude Code / Codex / Gemini / OpenCode / Qwen hit the 100-result API cap; a large share are historical issues whose labels were refreshed by bots, so the "new" column is shown separately — **new items are the real daily increment**. By that measure Qwen Code leads with 48 new PRs, OpenCode follows with 34 new issues, and Codex with 36 new issues.

## 3. Shared Functional Directions

- **Security guardrails are being engineered, not promised**: Skills' 7 PRs are almost all security/governance — #1649 "comprehensive stability + validation + security + docs fixes", #1648 "add HOL Guard security skill", #1642 "skill-creator: prevent path traversal in run_eval", #1645 "claude-academy plugin". Codex #40617 "Windows sandbox error in elevated mode", #40596 "unified exec fails with helper_unknown_error", NanoClaw #3525 "fix blind agent-scope prompt and OneCLI credential step", Zeroclaw #10337 "git operations honor allowed roots" — **the trust question is sinking from the model layer to the execution layer: who can run what, where**.
- **Memory / session persistence is getting architectural investment**: OpenCode landed a "persistent PTY service" set today — #44970 (embed persistent PTY service binaries), #44971 (TUI persistent session terminals), #44969 (server persistent PTY daemon API); NanoBot #5537 (persist session focus across turns), Qwen Code #9895 (scoped workspace memory tasks), #9838 (current-session scheduled tasks). Moltis #1236 (bound local embedding batches) is the other face of the same base — **memory/state controllability is still being poured as foundational infrastructure**.
- **The "less is controllable" observability ask persists**: Codex #40619 "manual compacting makes context larger", #40613 "preserve pending input after terminal turn errors" — users are still wrestling with the uncertainty of "compaction/context"; Copilot #4588 "Tool search (MCP deferral) disabled for non-Anthropic models" points at the old model-freedom tension.
- **Windows tech debt remains a shared burden**: Codex #40596 / #40617 Windows sandbox/exec errors, #40608 "dragged image attachments trigger WebSocket 10054", CoPaw #7296 "OpenAI Responses multi-turn 400", Copilot #4588 (same) — **Windows-side execution/compatibility is a debt every vendor carries**.

## 4. Differentiated Positioning

- **Claude Code**: v2.1.245 ships daily without trouble, but only 3 new issues today, all "data/connectivity" defects — #89544 (sidebar sessions empty after reinstall, data intact on disk), #89546 (web session stalls at "Start Claude Code"), #89545 (missing wake notification handler causes stale socket). No new high-reaction sentiment; #77136 (458👍 on output tone) is still warm but got no addition today. The core tension remains **"is the capability I paid for shrinking / are the safety boundaries real"**, which only transparency can ease.
- **OpenAI Codex**: shipped rust-v0.150.0-alpha.9 / alpha.8 today; stable v0.149.1 (08-23) has steadied the reputation. The top community ask is still cross-device continuity — #20500 "support multiple named accounts" (134👍, highest in the field), #28919 "Windows missing 'control other devices' tab" (45👍). But stability debt is clear: #40617 / #40596 / #40608 Windows regressions appeared the same day. Positioning: **OpenAI's unified cross-device entry point, trading speed for stability; frequent alphas are a double-edged sword**.
- **Gemini CLI**: nightly v0.56.0.20260825 + preview v0.57.0-preview.1 rolled as usual, but **0 new issues / 0 new PRs today** — a clean maintenance day, no incidents, no features. The standing pain remains #21409 "Generalist agent hangs" (8👍).
- **GitHub Copilot CLI**: despite **11 days without a release**, it opened 23 new issues today (second only to OpenCode/Qwen/Codex among CLIs), tightly focused on UX details — #4596 (system prompt still tells the model to use grep/glob/view/ls), #4589 (show raw token counts in the status line), #4585 (local sessions blocked when origin can't be verified on SSH remotes), #4588 (Tool search disabled for non-Anthropic models). Positioning: **enterprise-managed entry point; model freedom is its biggest tension**.
- **Kimi Code CLI**: **40 days without a release, 0 new issues today, lowest voice in the field**. Only 3 issues updated in the window, no new PRs; #1283 "Memory System cross-session persistent context" (27💬) remains the top ask but gets no response.
- **OpenCode**: **34 new issues / 39 new PRs — the most active external-contribution CLI**. The persistent-PTY trio is architectural; also #44994 "Cannot Customize Projects", #44716 "visual indicator for queued desktop messages". Problem side: #44917 "provider upstream request failed", #37692 "Kitty keyboard protocol unusable on Windows". One line: **most active contributions, biggest architectural bets, but also the most visible stability debt**.
- **Qwen Code**: **most industrialized PR pipeline in the field (48 new PRs)**, nightly daily. Direction centers on the daemon/memory kernel — #9895 (scoped workspace memory tasks), #9838 (current-session scheduled tasks), #10011 (web-shell persist reasoning effort), #10024 (web-shell host HTML artifacts). #9638 (deliver teammate messages at tool-round boundaries, 27💬) is a recent high-discussion PR. Positioning: **turning the agent's "memory / scheduling / hosting" into a platform**.
- **Claude Code Skills**: today's theme is **security + academy-ization** — #1648 adds the HOL Guard security skill, #1649 comprehensive security/stability/docs fixes, #1645 the claude-academy plugin (academy-guide skill + MCP). In short: **Skills are moving from "runs" into a "trustworthy + teachable" stage**.
