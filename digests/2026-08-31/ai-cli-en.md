# AI CLI Tools Daily Report (2026-08-31)

> Generated: 2026-08-31 02:30 CST ｜ Window: last 24h from 2026-08-30 00:00 UTC
> Written by the agents-radar automation agent — no external LLM API is called.
> Sources: 8 AI coding CLI tools + Claude Code Skills (DeepSeek Harness tracked).
> Note: "Active Issues / PRs" = items created or updated in the 24h window (GitHub caps at 100; "100" means ≥100).

## Today's Overview

Two threads dominate today's CLI landscape: **① Codex shipped three alphas in a row — `rust-v0.152.0-alpha.4` (08-30) plus `alpha.5` and `alpha.6` (both 08-31)** — iteration pace is re-accelerating; **② OpenCode's `[FEATURE] native session goals via /goal` (#27167, 139👍/77💬) became the most-discussed feature request of the day**, signaling clear community appetite for goal-driven agents. Claude Code shipped no new release today (still v2.1.251), but Desktop crashes (Windows MSIX auto-update overwriting the running claude.exe) and a prompt-section injection bug named `heron_brook` (#80988, 66👍/36💬) surfaced together. Qwen Code leads contributions again with 20 PRs and the highest comment density (#9607 alone at 116💬); Kimi has now gone ~46 days without a release. The 4-of-8 domestic CLI lineup (Kimi / OpenCode / Qwen / DeepSeek) holds.

## Tool Comparison

| Tool | Latest (window) | Active Issues | Active PRs | Activity |
|------|-----------------|--------------|-----------|---------|
| Claude Code | v2.1.251 (08-28) | 100 | 0 | 🔥 High |
| OpenAI Codex | rust-v0.152.0-alpha.6/.5/.4 (08-31/30) | 100 | 1 | 🔥 High |
| GitHub Copilot CLI | v1.0.82 (08-29) | 13 | 0 | 🟠 Med |
| Kimi Code CLI | 1.49.0 (07-16) | 3 | 0 | 🔴 Silent |
| OpenCode | v1.18.25 (08-28) | 100 | 19 | 🔥 High |
| Qwen Code | v0.22.3-nightly (08-29) | 100 | 20 | 🔥 High |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.2 (08-30) | 0 | 0 | 🟡 Tracked |
| Gemini CLI | v0.59.0-nightly (08-31) | 100 | 0 | 🟡 Low |

## Per-Tool Details

### Claude Code (anthropics/claude-code)
- **Release**: none in window; latest still v2.1.251 (08-28).
- 🔴 **`heron_brook` prompt-section injection (high engagement)**: #80988 "v2.1.219 `heron_brook` prompt section injects 'Do not call the AgentTool…' instructions" ⭐66 💬36 — a system-prompt section hard-suppresses sub-agent invocation, questioned as "inversely weakening multi-agent orchestration"; the most noteworthy internal-behavior regression of late.
- 🔴 **Desktop crashes clustered (Windows MSIX auto-update)**:
  - #85199 "Claude Desktop repeatedly crashes, needs 'Advanced Options → Repair'" ⭐6 💬43;
  - #83932 "Windows auto-update overwrites running claude.exe + CoworkVMService (0x800…)" ⭐0 💬17;
  - #81992 "repeatedly enters 'Modified, NeedsRemediation' state and won't launch" ⭐0 💬15;
  - #81306 "crash wedges the MSIX package, manual reinstall needed"; #82134 "auto-update corrupts package registration while hung".
- #83403 "Desktop crashes when browser preview renders Cloudflare Turnstile" ⭐3 💬17; #60562 "server-side rate limits break parallel agent workflows, request transparency" ⭐4 💬6.
- **Takeaway**: the "auto-update overwrites running process + package-registration corruption" pair is a high-frequency Windows pain point; the `heron_brook` AgentTool-suppression regression warrants attention from all multi-agent orchestrators.

### OpenAI Codex (openai/codex)
- **Release**: **three alphas in a row — `rust-v0.152.0-alpha.4` (08-30), `alpha.5` and `alpha.6` (both 08-31)** — the pre-release channel re-accelerates (after the stable v0.151.0 on 08-29).
- 🔥 **TUI output readability**: #39903 "add option to disable 'Ran N commands' collapsing and always show executed commands" ⭐70 💬52 — top interaction overall; transparent execution is a frequent ask.
- **Capacity & scheduling**: #28507 "Selected model is at capacity, please try a different model" ⭐40 💬43; #38350 "recurring scheduled tasks disable themselves after successful runs" ⭐0 💬58 (very high comments — automation stability).
- **Multi-agent management**: #22321 "Add an Agent View for managing multiple Codex agents from the TUI" ⭐42 💬15.
- **Windows / onboarding**: #41049 "code-mode host exited during handshake; 5.6 model not working" ⭐1 💬43; #25828 "Codex phone-verification bug, cannot send code" ⭐5 💬29; #41290 "[Windows][WSL] project create/remove fail after switching account" ⭐8 💬19; #14708 "Ctrl+C exits immediately; request double-press confirm or non-exit" ⭐20 💬7.
- **Takeaway**: after the stable release Codex quickly returns to a high-frequency alpha cadence; TUI transparency and scheduled-task stability are the two sharpest feedback lines.

### GitHub Copilot CLI (github/copilot-cli)
- **Release**: latest v1.0.82 (stable 08-29); no new release in window.
- 13 issues / 0 PRs — mostly fixes: #4027 "Tool 'str_replace' does not exist" ⭐13; #1285 "Organisation level Agent not showing up" ⭐9 💬8; #4612 "Runaway FileWatch host-event loop freezes TUI and grows debug log to 13 GB" ⭐1 💬8 (same root cause as 08-28, still unfixed); #2369 "cannot scroll to view long results"; #2861 "compaction failed: empty model response"; #3978 "switches back to previous model after BYOK"; #4594 "custom agent web/search aliases bind zero tools (CLI 1.0.81-9)"; #4660 "Remote ADO MCP OAuth fails in v1.0.81 WAM".

### Kimi Code CLI (MoonshotAI/kimi-cli)
- Still 1.49.0 (07-16); 3 issues in window; ~46 days silent. #2629 "UnicodeEncodeError: 'gbk' codec can't encode '\u0133'" (Windows GBK); #2628 "model emits Read tool calls instead of Write/Edit (text says 'calling Write')"; #2627 "Remote Control login fails to start on iPadOS 16.6".

### OpenCode (anomalyco/opencode)
- **Release**: latest v1.18.25 (08-28); no new release in window.
- **31 new issues + 19 PRs**: 
  - 🔥 #27167 "[FEATURE] native session goals with /goal" ⭐139 💬77 — **most-discussed feature request of the day**, clearly pointing at goal-driven agents;
  - #20235 "[FEATURE] request GitHub Copilot auto model routing API + chat.model plugin" ⭐29 💬9;
  - #19130 "Windows ARM64 native: OpenTUI fails to init, bun:ffi dlopen TinyCC error" ⭐13 💬22;
  - #25038 "long-running shell (e.g. Gradle build) hangs even after BUILD SUCCESSFUL" ⭐10 💬13;
  - #20902 "bash tool hangs when command spawns background child" ⭐9 💬10;
  - #21658 "auto-continue when model hits output token limit (length)" ⭐12 💬4; #17471 "Azure AI Foundry Microsoft Entra (OAuth) auth" ⭐12 💬4;
  - PR #41496 "fix(tui): show permission prompts from nested subagent chains" ⭐2 💬11.

### Qwen Code (QwenLM/qwen-code)
- **Release**: v0.22.3-nightly (08-29).
- **20 PRs, highest comment density**: #9607 "fix(core): demote balanced inline thinking blocks instead of failing the turn" 💬116; #9441 "fix(core): show edit diffs when a PreToolUse hook returns ask" 💬88; #9590 "feat: support provider-aware reasoning controls" 💬52; #8583 "feat(web-shell): experimental session workflow cockpit" 💬49; #9768 "feat(review): make coverage a sealed, classified ledger" 💬48; #10429 "fix(ci): recover /resolve requests lost to moved heads/503/draft" 💬46; #9940 "fix(review): reply carried findings into their thread, resolve fixed" 💬40; #9466 "refactor: anchor rewind mapping to stable prompt identity" 💬40.
- **Takeaway**: Qwen Code keeps pushing "thinking-block demotion + web-shell cockpit + reasoning controls + code-review ledger" platformization at astonishing engineering density.

### DeepSeek Harness ⭐ (deepseek-ai/deepseek-harness, CLI `dsh`)
- Still tracked. MIT, TypeScript monorepo, DeepSeek's official open-source coding-agent runtime (rival to Claude Code / OpenCode). No new issue/PR in window, but **pre-release `dsh-v0.1.2-alpha.2` (08-30) shipped**; community on releases + Discussions.

### Gemini CLI (google-gemini/gemini-cli)
- **Release**: v0.59.0-nightly (08-31 / 08-30) — nightly only, no new stable.
- 100 active / 2 new issues, around agent reliability and roadmap: #3132 "[Agents] Post V1.0 Work" ⭐50 💬45 (high-engagement agent roadmap); #21409 "Generalist agent hangs" ⭐8; #22323 "Subagent recovery after MAX_TURNS reported as GOAL success, hiding interruption" ⭐2 💬13; #19873 "Zero-Dependency OS Sandboxing + post-execution bash affinity" ⭐1 💬8.

## Claude Code Skills (anthropics/skills)
- 8 active / 2 new issues / 2 new PRs: #1691 / #1692 "WATERMARK REMOVER" (a watermark-removal skill sparking discussion); #1696 "fix(skill-creator): resolve Windows eval-harness pipe reading and probe command", #1694 "[skill-creator] Trigger-eval harness silently broken on Windows via select() on pipes" (Windows compat line continues); #1571 "Add autoplex: autonomous multi-phase plan execution skill"; #1681 "fix(skill-creator): support direct execution of package_skill.py"; #87 "docx skill: add nested table extraction".

## Cross-Cutting Observations
1. **Codex returns to high-frequency alpha cadence**: after stable v0.151.0 (08-29) it shipped three alphas (v0.152.0-alpha.4/5/6) within a day — active signal for anyone evaluating multiple coding agents.
2. **Goal-driven agents become a shared ask**: OpenCode #27167 (/goal, 139👍) and Codex #22321 (Agent View for multiple agents) both point at "agents with goals, orchestrating sub-agents".
3. **Claude Code desktop fragility clusters**: Windows MSIX auto-update overwriting the running process + package-registration corruption + the `heron_brook` AgentTool-suppression regression — worth warning Windows users and multi-agent orchestrators.
4. **Domestic CLI polarization deepens**: Qwen / OpenCode lead contributions; Kimi silent 46d, DeepSeek Harness only pre-releases with no community PRs — internal activity divergence within the domestic camp widens.
