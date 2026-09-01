# AI CLI Tools Daily Digest (2026-09-02)

> Generated: 2026-09-02 02:30 CST ｜ Data window: last 24h (as of 2026-09-01 18:33 UTC)
> Written by the agents-radar automation agent — no external LLM API (incl. DeepSeek) was called.
> ⭐ Sources: 8 AI coding CLI tools + Claude Code Skills (DeepSeek Harness tracked).
> Note: "Active Issue / PR" counts items created or updated in the 24h window (API caps at 100; ≥100 means capped).

## Today's Overview

Two storylines dominate today's CLI scene: **① Kimi Code broke ~46 days of silence with the 1.50.0 release (#2632), shipping a Codex-style `$ list skills` (#742) and a one-key migration update flow (#2630)** — a long-awaited variable in the domestic-CLI landscape; **② Claude Code shipped two releases in the window (v2.1.252 → v2.1.257, 09-01) but surfaced two ultra-high-engagement issues**: `#38335` (Claude Max quota draining abnormally fast, ⭐545/💬841 — highest engagement overall) and `#31005` (support AGENTS.md and .agents/skills/, ⭐459). Codex landed stable v0.152.0 and immediately pushed two alphas (v0.153.0-alpha.1/2); Qwen Code led comment density with 80 PRs (#9607 alone has 126💬); OpenCode pushed 58 PRs focused on provider routing and UX polish.

## Tool Comparison Table

| Tool | Latest version (in window) | Active Issues | Active PRs | Activity |
|------|---------------------------|---------------|------------|----------|
| Claude Code | v2.1.257 (09-01) | ≥100 | 0 | 🔥 High |
| OpenAI Codex | rust-v0.152.0 (stable, 09-01) + v0.153.0-alpha.1/2 (09-01) | 86 | 14 | 🔥 High |
| GitHub Copilot CLI | v1.0.83-1 (09-01) | 32 | 0 | 🟠 Medium |
| Kimi Code CLI | 1.50.0 (09-01) | 2 | 3 | 🟢 Reviving |
| OpenCode | v1.18.25 (08-28) | 42 | 58 | 🔥 High |
| Qwen Code | cua-driver-rs-v0.20.3 (sub-pkg, 09-01) | 20 | 80 | 🔥 High |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.4 (09-01) | 0 | 0 | 🟡 Tracked |
| Gemini CLI | v0.59.0-nightly (09-01) | ≥99 | 1 | 🟡 Low |

## Per-Tool Details

### Claude Code (anthropics/claude-code)
- **Releases**: two in-window — v2.1.252 (08-31), v2.1.257 (09-01); daily cadence restored.
- 🔥 **`#38335` Claude Max quota draining abnormally fast (highest engagement overall)**: ⭐545 💬841 — "session quota drains abnormally fast since Mar 23", massive community resonance, hitting the core pain point of pricing/quota experience.
- 🔥 **`#31005` Support AGENTS.md and .agents/skills/**: ⭐459 — long-standing community ask, pointing at a "project-level agent config + skill directory" consensus.
- **Desktop / connectivity stability**:
  - `#85891` "Claude Desktop (Win11) main window always stays on top of other apps" ⭐122 💬55;
  - `#34255` "Remote Control auto-reconnect doesn't work — connection drops frequently" ⭐106 💬70;
  - `#84352` "CVP-approved org still receives cyber safeguard blocks" ⭐26 💬186 (very high comments, enterprise compliance pain).
- `#44243` "Support multiple Slack workspaces in built-in Slack connector" ⭐94 💬41.
- **Takeaway**: Claude Code's double release stabilizes cadence, but "abnormal quota drain + desktop always-on-top + Remote Control reconnect" form three feedback lines hitting daily usability.

### OpenAI Codex (openai/codex)
- **Releases**: **stable rust-v0.152.0 (09-01) landed, then two pre-releases v0.153.0-alpha.1 / alpha.2 (09-01) the same day**, plus v0.152.0-alpha.7.2 — stable and alpha dual channels iterating at high speed.
- 🔥 **`#11061` Easily share user preferences across machines**: ⭐84 — multi-machine config sync is a top ask.
- **Regressions & approval**: `#37403` "[macOS][regression] Desktop cannot resume Remote Control / CLI thread" ⭐34 💬45; `#39973` "Retiring approval_policy=untrusted without deprecation weakens execution-approval" ⭐35 💬14.
- **Resource leak**: `#30408` "MCP server processes leak: per-thread processes never cleaned up (9+ GB RSS)" ⭐8 💬34 — long-session memory hazard.
- **Multi-agent**: `#20077` "MultiAgentV2 spawn_agent defaults to full-history fork, rejecting agent_type/model" ⭐16 💬12; `#27117` "Windows standalone update inherits PSModulePath into powershell.exe" ⭐19 💬27.
- **Takeaway**: After the stable drop, Codex quickly returns to high-frequency alpha cadence; cross-machine prefs, Remote Control regression, and MCP memory leak are the three sharpest feedback lines.

### GitHub Copilot CLI (github/copilot-cli)
- **Release**: latest v1.0.83-1 (09-01 stable), no new release in window.
- 32 issues / 0 PRs, mostly fixes & UX:
  - `#13` "CLI input should have a vi/vim input mode" ⭐97 (top voted, closed);
  - `#4438` "disable-model-invocation: true makes a skill unreachable, not manual-only" ⭐5;
  - `#3688` "Repository-level custom agents resolved relative to git root, but skills and .mcp don't follow" ⭐3;
  - `#4525` "1.0.81-1 sends legacy `initialize` after successful modern `server/discover`" ⭐0 💬4;
  - `#4414` "BYOK custom providers return local 403 before requests reach provider"; `#4113` ACP mode doesn't implement session/close.

### Kimi Code CLI (MoonshotAI/kimi-cli)
- 🟢 **Broke ~46 days of silence with the 1.50.0 release (#2632, 09-01)** — a rare move from a domestic CLI.
- 2 issues / 3 PRs in window:
  - `#742` "Add `$ list skills` like codex" — aligning with Codex's skill-listing UX;
  - `#2630` "feat(shell): deprecation-aware update flow with one-key migration to Kimi Code";
  - `#1292` "Sometimes gets stuck when calling Task"; `#1287` "unable to write a prompt for the next task while executing the previous one" (closed).
- **Takeaway**: Kimi's revival centers on "skill visibility + smooth migration" — an important signal in the domestic-CLI landscape.

### OpenCode (anomalyco/opencode)
- **Release**: still v1.18.25 (08-28), no new release in window.
- **42 new issues + 58 PRs**:
  - `#20235` "[FEATURE] Request GitHub Copilot auto model routing API + chat.model plugin" ⭐38 💬10 (closed,对标 Copilot routing);
  - `#10490` "[Feature] Add config to disable copy-on-select behavior" ⭐34 💬18;
  - `#1010` "Allow selection of inference provider when using OpenRouter" ⭐21 💬12 (closed);
  - `#3439` "[FEATURE] custom model aliases" ⭐11 💬11 (closed);
  - `#34344` "Unlimited usage Exploit on opencode models" ⭐11 💬7;
  - PR `#26861` "fix(tui): Old messages disappearing during long sessions" ⭐8 💬2.

### Qwen Code (QwenLM/qwen-code)
- **Release**: sub-package cua-driver-rs-v0.20.3 (09-01).
- **20 issues + 80 PRs, highest comment density**:
  - `#9607` "fix(core): support hybrid thinking streams for Qwen3" 💬126;
  - `#9260` "fix(web-shell): keep a manual session name across /clear (#8977)" 💬90;
  - `#9590` "feat: support provider-aware reasoning controls" 💬53;
  - `#9768` "feat(review): make coverage a sealed, classified ledger" 💬52;
  - `#9940` "fix(review): reply carried findings into their thread, resolve fixed ones" 💬46;
  - `#9739` "feat(core): bind PRs created via `gh pr create` in the session shell" 💬45.
- **Takeaway**: Qwen Code keeps running the "hybrid thinking + web-shell workflow + provider-aware reasoning + code-review ledger" platformization route at astonishing engineering density.

### DeepSeek Harness ⭐ (deepseek-ai/deepseek-harness, CLI `dsh`)
- Tracked. MIT-licensed TypeScript monorepo, DeepSeek's official open-source coding-agent runtime (vs Claude Code / OpenCode).
- No community issues/PRs in window, but pre-release **dsh-v0.1.2-alpha.4 (09-01)** exists; activity centered on releases & Discussions.

### Gemini CLI (google-gemini/gemini-cli)
- **Release**: v0.59.0-nightly (09-01) — nightly only, no new stable.
- ≥99 active / 1 PR, focused on agent reliability & roadmap:
  - `#21409` "Generalist agent hangs" ⭐8 💬8;
  - `#22323` "Subagent recovery after MAX_TURNS reported as GOAL success, hiding interruption" ⭐2 💬13;
  - `#19873` "Zero-Dependency OS Sandboxing + post-exec model bash affinity" ⭐1 💬9;
  - `#21968` "Gemini does not use skills and sub-agents enough" ⭐2 💬6;
  - `#15269` "Missing Subagent Hook Events" ⭐0 💬8; `#22745` "Assess impact of AST-aware file reads/search/mapping" ⭐1 💬7.

## Claude Code Skills (anthropics/skills)
- 3 issues / 11 PRs (no new release):
  - `#1643` "Proposal: codehealth-mcp, a maintainability gate at agent checkpoints";
  - `#1669` "mcp-builder: evaluation.py discards a completed run on Windows — write_text() issue";
  - `#1698` / `#1700` "claude-api skill: 4 dead URLs in live-sources.md, fixed";
  - `#1704` "Update claude-api skill: Claude Fable 5.1 / Mythos 5.1, Managed Agents updates";
  - `#1703` "Add md2video-audio skill"; `#1702` "Add loopify: a standing brief + one /loop line for repeating jobs";
  - `#1694` "fix(skill-creator): resolve Windows eval harness pipe reading & probe commands".

## Cross-Cutting Observations
1. **Kimi revives, easing domestic-CLI polarization**: 1.50.0 (#2632) breaks ~46 days of silence with skill listing + one-key migration; yet DeepSeek Harness still only has alpha pre-releases and no community PRs — internal divergence persists.
2. **Claude Code double release + two ultra-high-engagement issues**: v2.1.257 stabilizes cadence; `#38335` (quota drain, 545👍) and `#31005` (AGENTS.md, 459👍) show "quota experience" and "project-level agent config" are the two sorest points.
3. **Codex stable + alpha dual-channel fast iteration**: v0.152.0 stable lands and same-day v0.153.0-alpha ships; cross-machine prefs and MCP memory leak lead.
4. **Qwen / OpenCode lead platformization & provider routing**: Qwen's 80 PRs (hybrid thinking + review ledger) and OpenCode's 58 PRs (Copilot routing + model aliases) both point at "multi-provider routing + stronger agent orchestration".
