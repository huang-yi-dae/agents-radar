# AI CLI Tools Daily Report (2026-08-28)

> Generated: 2026-08-28 09:52 CST ｜ Data window: since 2026-08-27 00:00 UTC (~24h)
> Written by the agents-radar automation agent without any external LLM API call.
> ⭐ New member this issue: **DeepSeek Harness** is now part of the Agent CLI sources.

## Overview

The 8 AI coding CLI tools plus Claude Code Skills were broadly active in the last 24h. Claude Code, Codex, OpenCode and Qwen Code keep a daily / every-other-day cadence; Copilot CLI pushed a 1.0.82 prerelease; DeepSeek Harness appears for the first time with an 08-27 release. Two quality signals deserve attention: Claude Code's glibc 2.44 SIGSEGV regression is still not officially closed, and Copilot CLI shipped a severe TUI-freeze bug that grew its debug log to 13 GB.

## Tool activity comparison

| Tool | Latest (in window) | Releases | New Issues | New PRs | Activity |
|------|-------------------|----------|-----------|---------|----------|
| Claude Code | v2.1.250 (08-28) | 2 | 16 | 0 | 🔥 High |
| OpenAI Codex | rust-v0.151.0-alpha.7 (08-27) | 2 | 36 | 15 | 🔥 High |
| GitHub Copilot CLI | v1.0.82-0 (08-27) | 2 | 25 | 0 | 🟠 Medium |
| Kimi Code CLI | 1.49.0 (07-16) | 0 | 1 | 1 | 🔴 Quiet |
| OpenCode | v1.18.23 (08-25) | 2 | 12 | 53 | 🔥 High |
| Qwen Code | v0.22.2 (08-26) | 2 | 12 | 59 | 🔥 High |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.1 (08-27) | 2 | 0 | 0 | 🟡 New |
| Gemini CLI | v0.59.0-nightly (08-27) | 2 | 1 | 1 | 🟡 Low |

## Per-tool details

### Claude Code (anthropics/claude-code)
- **Releases**: v2.1.250 (08-28) + v2.1.248 (08-27), steady cadence.
- ⚠️ **Regression unaddressed**: #89390 "Claude Code 2.1.243 crashes with SIGSEGV on startup (null pointer dereference)" ⭐12 still OPEN. This continues the glibc 2.44 segfault regression tracked in the 08-26 issue (same root cause as #89369 / #89427); no official fix confirmed in-issue.
- New: #89648 (Windows MSIX: orphaned Claude.exe helper locks the executable across upgrades), #90250 (GPU process recurring crash since v2.1.237, still present in v2.1.246).
- **Takeaway**: Windows users are largely unaffected; on Linux/Arch/WSL with glibc 2.44, pin to 2.1.241 until fixed.

### OpenAI Codex (openai/codex)
- **Releases**: rust-v0.151.0-alpha.7 (08-27) + alpha.6, consecutive prereleases.
- **Windows / macOS desktop pain**: #40700 (Codex Desktop won't start: bundled codex.exe relocation fails), #40968 (Send button spins forever, prompts never submit), #40815 (repeated sign-out on macOS while CLI/web stay authed), #40782 (macOS 26 global UI text thinner/blurrier).
- PR trend: #41232 expose PowerShell version in env context, #41227 use compatible PowerShell for elevated Windows sandbox, #41219 retry confirmed remote registration conflicts.

### GitHub Copilot CLI (github/copilot-cli)
- **Releases**: v1.0.82-0 (08-27 prerelease) + v1.0.81 (08-26 stable).
- 🔴 **Severe bug**: #4612 "Runaway FileWatch host-event loop freezes TUI and grows debug log to 13 GB".
- #4645 `session.resume` silently ignores `model`; #4642 make `--name` create-or-resume; #4621 rubber-duck reviews leave no verifiable record.

### Kimi Code CLI (MoonshotAI/kimi-cli)
- Latest stable still 1.49.0 (07-16); no new release in window (40+ days quiet).
- #2621 user complaint about Kimi API pricing; PR #2622 bump asyncssh 2.23.1 (GHSA-2wxc-x7rj-hg8f).

### OpenCode (anomalyco/opencode)
- **Releases**: v1.18.23 (08-25) + v1.18.22 stable.
- **53 PRs, very active**: #44826 keep editor inert during IME composition, #45780 render local Markdown images via server, #45794 refresh Kobalte/Solid primitives, #45450 refresh Console models after session move.
- Issue #45802 bun crash on hyprland small-screen tile; #45803 $5 referral reward applied to wrong account.

### Qwen Code (QwenLM/qwen-code)
- **Releases**: v0.22.2 (08-26) + cua-driver-rs-v0.20.1 (08-26).
- **59 PRs, most active**: #10098 decouple permissions.allow from tool registration (tools.eager), #10024 share HTML artifacts via managed hosting, #10011 persist reasoning effort, #10119 emit Step 3A fan-out as a workflow script, #10036 route release Linux jobs to ECS runner pool.

### DeepSeek Harness ⭐ (deepseek-ai/deepseek-harness, CLI: `dsh`)
- **First appearance in the digest.** MIT-licensed TypeScript monorepo, DeepSeek's official open-source coding-agent runtime, positioned against Claude Code / OpenCode.
- **In-window releases**: dsh-v0.1.2-alpha.1 (08-27 16:57) + dsh-v0.1.1-rc.2 (08-21) — active development.
- ⚠️ GitHub Issues are disabled (Discussions used instead), so issue/PR counts read 0; activity shows in releases. Real community heat appears in the Trending / HN reports.

### Gemini CLI (google-gemini/gemini-cli)
- **Releases**: v0.59.0-nightly (08-27 / 08-26).
- PR #29110 route read_file through FileSystemService; #29112 feature request: append to system prompt at launch.

## Claude Code Skills (anthropics/skills)
- 6 PRs, security/quality focused: #1681 skill-creator direct exec, #1680 prompt-fieldtest skill, #1678 path-traversal sanitize in run_eval.py, #1677 / #1676 mcp-builder streamable_http_client + utf-8 encoding.

## Cross-cutting observations
1. **Release cadence is bimodal**: Claude Code / Codex / Qwen / OpenCode ship daily or every other day; Kimi has been quiet 40+ days, Copilot CLI crawls 1.0.81→82.
2. **Cross-platform quality is the shared weak spot**: Codex (Windows startup), Claude Code (Windows GPU crash / MSIX lock), Copilot CLI (13 GB log) all expose desktop stability gaps.
3. **Domestic CLI roster expanded**: with DeepSeek Harness, Kimi / OpenCode / Qwen / DeepSeek now make 4 of 8 tools — a domestic coding-agent ecosystem is taking shape.
