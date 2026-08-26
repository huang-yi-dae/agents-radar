# AI CLI Tools Daily Report 2026-08-26

> Generated: 2026-08-26 02:30 (GMT+8) | Coverage: 7 CLIs + Claude Code Skills
> Data source: raw `gh api` pull over the last 24h (window from 2026-08-25T00:00:00Z). No LLM was used.
> This digest is produced by the agents-radar local automation. All summaries, comparisons, and writing are done by the executing agent — no external LLM API was called.

- [Claude Code](https://github.com/anthropics/claude-code)
- [OpenAI Codex](https://github.com/openai/codex)
- [Gemini CLI](https://github.com/google-gemini/gemini-cli)
- [GitHub Copilot CLI](https://github.com/github/copilot-cli)
- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-cli)
- [OpenCode](https://github.com/anomalyco/opencode)
- [Qwen Code](https://github.com/QwenLM/qwen-code)
- [Claude Code Skills](https://github.com/anthropics/skills)

---

## Cross-Tool Comparison

# AI CLI Tools Cross-Tool Comparison Report (2026-08-26)

## 1. Ecosystem Overview

The split between the "daily-release tier" and the "frozen tier" widened again today:

- **Released today**: Claude Code **v2.1.245**, Codex **rust-v0.150.0-alpha.9** (plus alpha.8), Gemini CLI **v0.58.0-preview.0** + nightly, OpenCode **v1.18.23**, Qwen Code **nightly.20260825**, EasyClaw **v1.8.115**, LobsterAI **2026.8.25**, CoPaw **v2.1.1-beta.3**, NanoClaw **v2.3.0**, Moltis **20260824.01** — active projects keep "daily release" as the default cadence.
- **Frozen**: Copilot CLI stuck at **v1.0.81-9 (08-14, 12 days)**, Kimi at **1.49.0 (07-16, 41 days)**, PicoClaw nightly (07-02), TinyClaw v0.0.20 (03-26), NullClaw v2026.5.29 (05-29), ZeptoClaw v0.9.2 (04-07) — silence has become structural.

The **PR factory** tiers hardened further: OpenClaw **58 PRs**, OpenCode **49**, Qwen **36**, NanoClaw **26**, Codex **25**, CoPaw **24**. Claude Code again shipped 0 PRs (repo closed to external PRs), but 2 of its 35 new issues are a **native build 2.1.243 segfault under glibc 2.44** regression (#89369 / #89427) — interposed free()/malloc symbol conflicts crash on startup. Treat it as a release-quality signal; avoid the 2.1.243 native build or roll back.

Security governance keeps sinking from "paper commitments" to "enforcement-layer trust": Skills added a **HOL Guard security skill** and comprehensive security fixes; Zeroclaw fixed git allowed roots and an AuditLogger hash-chain race poisoning; OpenClaw bounded JSON nesting depth (prevent native stack overflow) and made llama-cpp archive extraction safe; NanoClaw and others added MCP startup waits.

## 2. Per-Tool Activity (last 24h)

| Tool | New Issues | New PRs | Recent Release |
|------|-----------|---------|----------------|
| Claude Code | 35 | 0 | **v2.1.245 (08-25)** |
| OpenAI Codex | 25 | 25 | **rust-v0.150.0-alpha.9 (08-25)**, alpha.8 |
| Gemini CLI | 0 | 1 | **v0.58.0-preview.0 (08-25)** + nightly |
| GitHub Copilot CLI | 8 | 0 | v1.0.81-9 (08-14, **12 days stale**) |
| Kimi Code CLI | 0 | 0 | 1.49.0 (07-16, **41 days**) |
| OpenCode | 22 | 49 | **v1.18.23 (08-25)** |
| Qwen Code | 11 | 36 | nightly.20260825 |
| Claude Code Skills | 0 | 4 | — |

## 3. Highlights

### Claude Code (v2.1.245)
- Shipped **v2.1.245** (08-25). But 2 of 35 new issues are high-signal regressions: **native build 2.1.243 segfaults under glibc 2.44** (#89369 ⭐13 / #89427 ⭐11) due to interposed free()/malloc symbol conflicts.
- Others: missing Run button on bash blocks in split view, claude-vscode new-channel MCP connection failure, `/exit` lists sessions instead of terminating.

### OpenAI Codex (rust-v0.150.0-alpha.9)
- alpha.9 (08-25) + alpha.8. 25 PRs: turn trigger metadata, worktree settings parser, content item kinds on by default, rollout migration ordering.
- 25 issues: Windows localhost sidebar renderer high CPU, Desktop repeatedly logs out after responses, user rant "Stop probing relays! I paid ¥1,400/month Pro for 3 years", MCP `input_required` 2026-07-28 spec conformance failure.

### Gemini CLI (v0.58.0-preview.0)
- preview.0 (08-25) + nightly. Only 1 PR (changelog). Quiet day.

### GitHub Copilot CLI (v1.0.81-9, frozen 12 days)
- 8 issues, 0 PRs. MCP connects only 3/18 servers at startup with no retry, BYOK silently drops MCP images, parent-dir permission nag, paste bug. Complaints pile up during the freeze.

### Kimi Code CLI (1.49.0, frozen 41 days)
- 0 new issues/PRs. Fully silent.

### OpenCode (v1.18.23)
- 49-PR flood. **Rust rewrite** (#44816, 6💬) continues; session message search, office/PDF document preview, refined persistent terminal panes, reject oversized Bedrock event-stream frames.
- 22 issues: Ox Alpha Free fails with "Endpoint is unavailable" under OpenCode's high concurrency (#44850), muse-spark-1.2-contributor hangs / refuses 753-tool requests, Gemini Zen returns zero cached tokens for repeated prompts.

### Qwen Code (nightly.20260825)
- 36 PRs. **Standalone sessions for projectless tasks** (#9978, 20💬) is the hottest; trust a generated-scripts root (#9987, 16💬); web-shell session token usage panel, persist reasoning effort, compact view only.
- 11 issues: DeepSeek vision model (deepseek-v4-flash-vision-exp) drops image_url, v0.22.1 release failed, move release workflows to ECS runner.

### Claude Code Skills (anthropics/skills)
- 4 PRs: **HOL Guard security skill** (#1648), comprehensive stability/validation/security/docs fixes (#1649), pdf pypdf `get_form_fields()` migration, CoolProp Skill.

## 4. Takeaway
The daily-vs-frozen gap keeps widening; PR contribution concentrates in OpenCode / Qwen / OpenClaw; Claude Code's native-build segfault is today's most important quality regression; security governance keeps moving from paper to enforcement.
