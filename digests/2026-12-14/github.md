**stablyai/orca** — An open-source desktop "agent IDE" that runs a fleet of Claude Code, Codex, Cursor or other CLI agents on your own subscriptions. It uses parallel git worktrees, a coordinator agent that splits tasks among workers, SSH and cloud runtimes, diff review and PR drafting, and scheduled automations. Bots take requests from Slack, Linear or GitHub, and companion iOS and Android apps tell you when an agent needs input (TypeScript, MIT, ~181k stars, +19.8k this week, the top gainer).
*Worth a look:* It does what you currently stitch together by hand: several Claude Code sessions in parallel, which you can supervise from your phone.
Source: [GitHub](https://github.com/stablyai/orca)

**xtool-org/xtool** — A cross-platform Xcode alternative. It turns a SwiftPM package into an iOS app, then signs it, installs it on a device and talks to Apple Developer Services, all from Linux, WSL, Windows or macOS. Version 2.0 is in beta with hot reloading, Xcode-project builds and macOS app builds (Swift, MIT, ~18.1k stars, +1.6k this week, top of Swift trending).
*Worth a look:* If the workout app gets its SwiftUI rebuild, this could let a VPS or CI box build and sideload test builds without a Mac in the loop.
Source: [GitHub](https://github.com/xtool-org/xtool)

**jfarcand/mirroir-mcp** — An MCP server that lets Claude Code, Codex or Cursor drive a real iPhone through macOS iPhone Mirroring, with nothing installed on the phone. It has 47 tools (tap, type, swipe, OCR screen reading). Flows you explore once are saved as Markdown skills and compiled into replays that run in CI without an LLM. Only 14 read-only tools are on by default (Swift, Apache-2.0, ~550 stars, small but rising).
*Worth a look:* An agent could run end-to-end tests of the Capacitor journal build on a real device, with your real logins, before App Store submission.
Source: [GitHub](https://github.com/jfarcand/mirroir-mcp)

**RinDig/icm-architect** — A Claude Code skill (it also works in the Claude apps) that turns a process into an "Interpretable Context Methodology" workspace. Numbered folders set the order of steps, nesting sets what each step can see, and plain Markdown holds the state, with `AGENTS.md` as the entry file. It can also audit an existing repo or folder and propose a migration map (Python helpers, MIT, ~12.1k stars, +5.3k this week).
*Worth a look:* It replaces orchestration code with folders, which suits scheduled-task automations like this digest that should stay readable and survive cold starts.
Source: [GitHub](https://github.com/RinDig/icm-architect)

**jackwener/OpenCLI** — Turns websites into CLIs and lets agents drive your logged-in Chrome through a small extension and local daemon. Agents read structured DOM snapshots rather than screenshots, and output is JSON. It ships 170+ site adapters (Reddit, Hacker News and others) and installs as agent skills with `npx skills add jackwener/opencli` (JavaScript, Apache-2.0, ~33.4k stars, +1.5k this week).
*Worth a look:* It gives scheduled agents a reliable way to collect data from logged-in sites for dashboards. Watch the security trade-off of an agent driving your real browser session.
Source: [GitHub](https://github.com/jackwener/OpenCLI)
