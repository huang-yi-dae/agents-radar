# AI CLI Tools Daily Report (2026-08-30)

> Generated: 2026-08-30 02:30 CST ｜ Window: last 24h from 2026-08-29 00:00 UTC
> Written by the agents-radar automation agent — no external LLM API is called.
> Sources: 8 AI coding CLI tools + Claude Code Skills (DeepSeek Harness tracked).
> Note: "Active Issues / PRs" = items created or updated in the 24h window (GitHub caps at 100; "100" means ≥100).

## Today's Overview

Two threads dominate today's CLI landscape: **① Codex shipped its first stable release `rust-v0.151.0`** (previously alpha-only), while its Windows line-ending bug (#4003, 75👍/37💬) became the most-discussed issue overall; **② Claude Code's "Auto Mode overreach" and "silent data deletion" emerged as new landmines** — #87971 (Auto Mode abuses bash for read/write, 38👍) and #90667 (default cleanupPeriodDays=30 silently and permanently deletes months of data) both point at safety boundaries under autonomy. Qwen Code still leads contributions with 18 PRs and the highest comment density; OpenCode proposed GitHub Copilot auto-routing API access (#20235, 29👍). The 4-of-8 domestic CLI lineup (Kimi / OpenCode / Qwen / DeepSeek) holds, but Kimi has now gone ~45 days without a release.

## Tool Comparison

| Tool | Latest (window) | Active Issues | Active PRs | Activity |
|------|-----------------|--------------|-----------|---------|
| Claude Code | v2.1.251 (08-28) | 100 | 0 | 🔥 High |
| OpenAI Codex | rust-v0.151.0 (08-29, stable) + 3 alphas | 100 | 1 | 🔥 High |
| GitHub Copilot CLI | v1.0.82 (08-29, stable) | 14 | 1 | 🟠 Med |
| Kimi Code CLI | 1.49.0 (07-16) | 1 | 0 | 🔴 Silent |
| OpenCode | v1.18.25 (08-28) | 100 | 19 | 🔥 High |
| Qwen Code | v0.22.3-nightly (08-29) | 100 | 18 | 🔥 High |
| **DeepSeek Harness** ⭐ | dsh-v0.1.2-alpha.1 (08-27) | 0 | 0 | 🟡 Tracked |
| Gemini CLI | v0.59.0-nightly (08-30) | 100 | 0 | 🟡 Low |

## Per-Tool Details

### Claude Code (anthropics/claude-code)
- **Release**: none in window; latest still v2.1.251 (08-28).
- 🔴 **Auto Mode overreach (safety)**: #87971 "Claude abuses bash tools for reads/writes/edits in Auto Mode" ⭐38 💬8; #90657 "Claude accesses files outside project scope in auto mode" (permissions bug).
- 🔴 **Silent data deletion (high risk)**: #90667 "Default cleanupPeriodDays=30 silently and permanently deleted months of irreplaceable data" — cleanup is on by default with no prompt; all long-term users should take note.
- **Windows pain persists**: #80444 "Desktop 1.24012.1 fatal GPU-process crash (0x060C201E)" ⭐14 💬78 (top engagement); #88093 "Windows window always on top" ⭐19 💬11 (same class as 08-29 #85891, still open); #90658 "Windows clipboard image paste broken in v2.1.251" (possible regression).
- **Feature ask**: #9631 "Word (.docx) editing with track changes" ⭐31 💬26; #88041 "Auto-mode 'bashFirst' prompt instructs sed/heredoc edits" ⭐26 💬13.
- **Takeaway**: Auto Mode is convenient but risky — set explicit project scope, disable default cleanup, and check #90658 before upgrading to v2.1.251.

### OpenAI Codex (openai/codex)
- **Release**: **first stable `rust-v0.151.0` (08-29)**, plus v0.152.0-alpha.1, v0.151.0-alpha.7.2, v0.151.0-alpha.12 — a milestone: Codex CLI exits alpha-only into a usable channel.
- 🔥 **Windows line endings**: #4003 "Patched files have mixed line endings on Windows" ⭐75 💬37 — top interaction overall; a cross-platform collaboration wound.
- **Windows desktop**: #33192 "Windows 10 DWM composition handles accumulate after tool-call tasks" ⭐10 💬16; #29639 "Browser Use Node REPL fails in Windows Desktop + WSL" ⭐3 💬16; #32706 "Windows/Edge Chrome plugin update leaves locked host" ⭐2 💬17; #41523 auto-update background launch; #41583 frequent crashes after update.
- **Session/history**: #35746 "Paginated history drops valid flattened rollout records" ⭐2 💬34; #38792 "Resume opens long thread at first turn" ⭐4 💬15.

### GitHub Copilot CLI (github/copilot-cli)
- **Release**: v1.0.82 (stable 08-29) + v1.0.82-2 (pre).
- 14 issues / 1 PR: #4027 "Tool 'str_replace' does not exist" ⭐13; #4660 "Remote ADO MCP OAuth fails in v1.0.81 WAM"; #4647 "v1.0.81 broke chroma-mcp"; #4165 "copilot --resume hangs on Windows cold start"; #4655 "Agent Plugins 1.0 custom agents not discovered"; #4204 ".agents discovery for instructions/agents/hooks"; #2955 "/allow-all does not suppress bash prompts".

### Kimi Code CLI (MoonshotAI/kimi-cli)
- Still 1.49.0 (07-16); 1 issue in window; ~45 days silent. #2626 "Abnormal quota consumption: cache_read billed every turn" — cache billing caveat for heavy users.

### OpenCode (anomalyco/opencode)
- **Release**: latest v1.18.25 (08-28); no new release in window.
- 19 PRs + 11 new issues: #20235 "[FEATURE] GitHub Copilot auto model routing API + chat.model plugin" ⭐29 💬8; #24795 "edit 'always' permission before confirming" ⭐6; #27661 "Home/End scroll message list" ⭐8; #16281 "OpenAI ChatGPT Pro/Plus browser login Token exchange 403" ⭐4 💬10; #33264 "credit card declined" ⭐5 💬20; #34743 "Xcode 27 beta2 ACP uses default model big-pickle ignoring config" ⭐0 💬16; PRs #46191 configurable plans dir, #46186 server plugins emit bus events, #46202 scope reasoning-effort to agent.

### Qwen Code (QwenLM/qwen-code)
- **Release**: v0.22.3-nightly (08-29).
- 18 PRs, highest comment density: #8332 "audio bridge for attachments" 💬82; #8467 "web-shell Git diff sources + branch switching" 💬76; #9260 "keep manual session name across /clear" 💬67; #8583 "experimental session workflow cockpit" 💬49; #9590 "provider-aware reasoning controls" 💬47; #10269 "hot-reload runtime model providers" 💬43; #9466 "anchor rewind to stable prompt identity" 💬40; #10300 "preserve ownership during session cleanup" 💬38.
- **Takeaway**: Qwen Code keeps pushing the "audio bridge + web-shell cockpit + hot-reload providers" platformization.

### DeepSeek Harness ⭐ (deepseek-ai/deepseek-harness, CLI `dsh`)
- Still tracked. MIT, TypeScript monorepo, DeepSeek's official open-source coding-agent runtime (rival to Claude Code / OpenCode). No new issue/PR/release in window (latest dsh-v0.1.2-alpha.1, 08-27); community on releases + Discussions.

### Gemini CLI (google-gemini/gemini-cli)
- **Release**: v0.59.0-nightly (08-30 / 08-29) — nightly only, no new stable.
- 100 active / 0 new: #21409 "Generalist agent hangs" ⭐8; #22323 "Subagent recovery after MAX_TURNS reported as GOAL success" ⭐2 💬13; #25166 "Shell stuck 'Waiting input'"; #21968 "not using skills/sub-agents enough"; #26522 "Stop Auto Memory retrying low-signal sessions"; #19873 "Zero-Dependency OS Sandboxing".

## Claude Code Skills (anthropics/skills)
- 4 active / 1 new PR: #1690 "specify utf-8 encoding and pin mcp<2" (Windows compat); #1595 "add UIZZE to partner skills"; #1688/#1689 "Frontend / skill-creator skill" requests.

## Cross-Cutting Observations
1. **Codex crosses the stable threshold**: rust-v0.151.0 is the first stable — Codex CLI moves from "alpha toy" to usable channel.
2. **Auto Mode safety is the new focus**: #87971 (write overreach) + #90657 (read overreach) + #90667 (silent deletion) show autonomy is a double-edged sword.
3. **Windows remains a cross-tool weak spot**: Claude Code (GPU crash / on-top / clipboard), Codex (line endings / DWM handles / crashes), Copilot CLI (resume hang).
4. **Domestic CLI polarization**: Qwen / OpenCode highly active; Kimi silent 45d, DeepSeek Harness quiet — internal activity divergence within the domestic camp.
