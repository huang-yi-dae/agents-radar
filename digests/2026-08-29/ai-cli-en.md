# AI CLI Tools Daily Report (2026-08-29)

> Generated: 2026-08-29 09:43 CST ｜ Data window: since 2026-08-28 00:00 UTC (last 24h)
> Written by the agents-radar automation agent without calling any external LLM API.
> ⭐ Sources: 8 AI coding CLI tools + Claude Code Skills (DeepSeek Harness still tracked).

## Today's Overview

The 8 AI coding CLIs + Claude Code Skills stayed highly active in the last 24h: Claude Code, Codex, OpenCode, and Qwen Code keep a daily cadence; Codex shipped six alphas in one go (incl. today's alpha.12); Qwen Code landed stable v0.22.3 with a nightly already at 08-29. Two signal clusters stand out — **Windows stability remains a recurring pain point** (Claude Code's "window always-on-top" issue tops engagement at 90👍, Codex's Windows desktop issues concentrate), and **OpenCode's per-repo issues/PRs hit 100 with `opencode.db` ballooning past 13GB**. The 4-of-8 domestic-CLI lineup (Kimi / OpenCode / Qwen / DeepSeek) is unchanged.

## Tool Comparison

| Tool | Latest (in window) | Releases | New Issues | New PRs | Activity |
|------|-------------------|----------|-----------|---------|----------|
| Claude Code | v2.1.251 (08-28) | 2 | 100 | 0 | 🔥 High |
| OpenAI Codex | rust-v0.151.0-alpha.12 (08-29) | 6 | 90 | 10 | 🔥 High |
| GitHub Copilot CLI | v1.0.82-1 (08-27) | 2 | 25 | 0 | 🟠 Medium |
| Kimi Code CLI | 1.49.0 (07-16) | 0 | 7 | 1 | 🔴 Quiet |
| OpenCode | v1.18.25 (08-28) | 2 | 24 | 76 | 🔥 High |
| Qwen Code | v0.22.3 (08-28) | 2 | 15 | 85 | 🔥 High |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.1 (08-27) | 1 | 0 | 0 | 🟡 New |
| Gemini CLI | v0.59.0-nightly (08-28) | 3 | 99 | 1 | 🟡 Low |

## Per-Tool Details

### Claude Code (anthropics/claude-code)
- **Release**: v2.1.251 + v2.1.250 (08-28), steady daily cadence.
- 🔴 **High-engagement Windows bug**: #85891 "Claude Desktop (Windows 11): main window stays always-on-top" ⭐90 💬41 is the top issue in-window; #88093 is a duplicate (⭐19). #89680 / #89687 are still about orphaned MSIX-update processes and forced registration into a live AppX container.
- **Permissions**: #13340 "global/local settings.json allow permissions are not respected by Claude Code" ⭐51 💬26 (bug / area:permissions) — a long-standing permission-model sore point.
- **Takeaway**: Windows desktop users should watch the always-on-top and update-leftover issues; `allow` rules in permissions.json may still not take effect — verify explicitly.

### OpenAI Codex (openai/codex)
- **Release**: rust-v0.151.0-alpha.12 (08-29) + alpha.8~11 consecutive prereleases.
- **Windows / macOS desktop pain concentrates**:
  - #39903 "add an option to disable 'Ran N commands' collapsing and always show executed commands" ⭐64 💬42 — top transparency ask.
  - #28919 "Windows Codex app missing 'control other devices' tab in Settings > Connections" ⭐49.
  - #37403 "[macOS][regression] Desktop cannot resume Remote Control / CLI thread: already has an active…" ⭐32.
  - #33776 "ChatGPT.exe spawns hundreds of taskkill.exe/conhost.exe" ⭐27 (perf).
  - #38455 "ChatGPT desktop repeatedly spawns Computer Use workers and crashes with V8 OOM" ⭐16 💬39.

### GitHub Copilot CLI (github/copilot-cli)
- **Release**: v1.0.82-1 (08-27 prerelease) + v1.0.81 (08-26 stable).
- 25 issues, 0 PRs in-window — incremental stability work.
- #4480 "Atlassian MCP OAuth fails with RFC 8414 §3.3" ⭐6 💬7 (closed); #1392 "OmniSharp LSP fails to fully load a large project in default timeout" ⭐5; #4612 "Runaway FileWatch loop freezes TUI and grows debug log to 13 GB" still open; #4535 "`store_memory` fails in v1.0.81 prereleases: Instance id is required".

### Kimi Code CLI (MoonshotAI/kimi-cli)
- Latest stable still 1.49.0 (07-16), no new release in-window, relatively quiet (40+ days since release).
- #2625 "MCP tool calls bypass the built-in secret-file guards (arbitrary file read demo)" — security-relevant; #2623 "Plan mode loops on Bash echo / ReadFile instead of writing a plan".

### OpenCode (anomalyco/opencode)
- **Release**: v1.18.25 + v1.18.24 (08-28) consecutive stable.
- **76 PRs, high activity**: #34947 "feat(opencode): add dispatch controls to the task tool" ⭐18 💬7; #32425 "feat(opencode): interrupt a running subagent — steer / cancel / abort" ⭐7 💬5; #40142 "surface truncated turns instead of ending the loop"; #42771 "evict message diff patches from the event payload".
- ⚠️ **Storage risk**: #33356 "`event` table unbounded growth: opencode.db reaches 13GB+, mostly message.updated.*" ⭐9 💬24 (label 2.0). Long-running sessions need disk monitoring.
- 🇨🇳 **Tencent-related**: #45996 "Console Go provider.only: tencent breaks routing for mimo-v2.5" — a real pitfall when wiring domestic models.

### Qwen Code (QwenLM/qwen-code)
- **Release**: v0.22.3 (08-28 stable) + v0.22.3-nightly (08-29).
- **85 PRs, most active overall**, with striking comment volume:
  - #9607 "fix(core): demote balanced inline thinking blocks instead of failing the turn" 💬98.
  - #8332 "feat(cli): add audio bridge for attachments" 💬81.
  - #10036 "fix(ci): route release pipeline Linux jobs to the ECS runner pool" 💬77.
  - #8583 "feat(web-shell): experimental session workflow cockpit" 💬47.
  - #9895 "feat(daemon): support scoped workspace memory tasks" 💬43.
  - #9590 "feat: support provider-aware reasoning controls" 💬39; #9739 "feat(core): bind PRs created via `gh pr create` in the session shell" 💬39.
- **Takeaway**: Qwen Code is evolving from a "coding CLI" toward a platform with audio bridging + workspace memory + a workflow cockpit.

### DeepSeek Harness ⭐ (deepseek-ai/deepseek-harness, CLI `dsh`)
- Still tracked. MIT-licensed TypeScript monorepo, DeepSeek's official open-source coding-agent runtime, positioned against Claude Code / OpenCode.
- In-window release: dsh-v0.1.2-alpha.1 (08-27) remains the latest; the repo has GitHub Issues disabled in favor of Discussions, so issues/PRs are 0 — community heat lives in releases and Discussions.

### Gemini CLI (google-gemini/gemini-cli)
- **Release**: v0.59.0-nightly (08-28 / 08-27) + v0.57.0 stable (08-25) + v0.58.0-preview.0.
- 99 issues, 1 PR — agent-reliability focus: #21409 "Generalist agent hangs" ⭐8 💬8; #22323 "Subagent recovery after MAX_TURNS reported as GOAL success, hiding interruption" 💬13; #21968 "Gemini does not use skills and sub-agents enough"; #25166 "Shell command execution gets stuck with 'Waiting input'".

## Claude Code Skills (anthropics/skills)
- 7 PRs, mostly Windows compatibility & quality:
  - #1687 / #1686 "skill-creator crashes on Windows for any skill containing non-ASCII text (missing utf-8 encoding)".
  - #1685 / #1684 "claude-api: anchor SKIP provider grep to prevent substring matches (e.g. coherent); condense frontmatter description within 1024-char limit".
  - #1681 "skill-creator: support direct execution of package_skill.py and update usage paths".
  - #1683 "mcp-builder: specify utf-8 encoding in evaluation.py file writes".

## Cross-Cutting Observations
1. **Release cadence is bipolar**: Claude Code / Codex / Qwen / OpenCode ship daily or every other day; Kimi has been quiet 40+ days, Copilot CLI nudges only 1.0.81→82.
2. **Windows desktop is a shared weak spot**: Claude Code (always-on-top + MSIX leftovers), Codex (missing control-devices tab + runaway process spawning), Copilot CLI (13GB log) all expose desktop-stability gaps — cross-platform quality is the 2026 coding-agent exam.
3. **Storage & memory are the new frontier**: OpenCode's 13GB+ `opencode.db`, CoPaw / NanoClaw "long-term memory backends", and Qwen's workspace memory all point to the engineering problem of "how agents manage state over long runs".
4. **Domestic CLI expansion**: Kimi / OpenCode / Qwen / DeepSeek hold 4 of 8 seats, and OpenCode #45996 already wires in Tencent's mimo model — domestic coding agents and domestic LLMs are interconnecting.
