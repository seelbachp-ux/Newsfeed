**stablyai/orca** — An MIT-licensed desktop "agent development environment" (about 212k stars, ~3,000 today, the top daily riser on GitHub). It runs Claude Code, Codex and 30+ other CLI agents on your existing subscriptions in parallel git worktrees. It adds diff annotation, PR drafting, scheduled "bots" triggered from GitHub, Slack or Linear, and iOS/Android apps that alert you when an agent needs input.
*Why it's worth a look:* It does much of what a solo developer pieces together by hand: parallel Claude Code sessions, plus scheduled runs like this digest that you can steer from a phone.
Source: [GitHub](https://github.com/stablyai/orca)

**pingdotgg/t3code** — An MIT-licensed "control plane for coding agents" (about 111k stars, ~1,050 today). It drives Claude Code, Codex, OpenCode and any ACP agent through one interface on desktop, web, iOS and Android. Each thread can get its own worktree, with diff review and one-click commit, push and PR. Phones connect over the local network, Tailscale or T3 Connect.
*Why it's worth a look:* It is a lighter alternative to Orca. It keeps agents on your own machine and doesn't resell tokens, which suits a VPS-plus-phone workflow.
Source: [GitHub](https://github.com/pingdotgg/t3code)

**anthropics/sandbox-runtime** — Anthropic's Apache-2.0 `srt` tool (about 8.5k stars, ~435 today), the OS-level sandbox behind Claude Code. It wraps any process, including agents, local MCP servers and shell commands, with allow-lists for files and network access. It uses Seatbelt on macOS and bubblewrap on Linux, and has an alpha for Windows. It can also hide credentials and swap in the real values only on requests to approved hosts.
*Why it's worth a look:* After this month's malicious-skill campaigns, putting `srt` in front of third-party MCP servers and skills is a cheap safeguard. Install it with `npm i -g @anthropic-ai/sandbox-runtime`.
Source: [GitHub](https://github.com/anthropics/sandbox-runtime)

**alibaba/open-code-review** — Alibaba's Apache-2.0 AI code-review CLI (about 61k stars, ~445 today), which started as an internal tool. It sends a git diff to your LLM and returns comments on specific lines. It also has a full-file `ocr scan` mode and runs in GitHub Actions or GitLab CI. You can install it as an agent skill (`npx skills add alibaba/open-code-review`) and run it on your host agent's own model, so no separate API key is needed.
*Why it's worth a look:* It adds an automatic second review of pull requests in your React/TypeScript repos for no extra cost, inside the Claude Code workflow you already use.
Source: [GitHub](https://github.com/alibaba/open-code-review)

**Thysrael/Horizon** — An AI news radar (about 17k stars, ~360 today) that collects sources and writes daily briefings in English and Chinese.
*Why it's worth a look:* It does the same job as this digest, so it's worth checking how it picks and ranks sources for ideas.
Source: [GitHub](https://github.com/Thysrael/Horizon)
