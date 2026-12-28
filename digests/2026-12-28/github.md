**openhackai/OpenHack** — An open-source AI security scanner that runs locally, now about 6.3k stars, with roughly 3.7k gained this week. It scans source code and can pentest a running web app you own from a Docker sandbox. It works with Anthropic, OpenAI, Gemini and local OpenAI-compatible models, and source scans also run on a Claude Code subscription. It is AGPL-3.0 from v2.1, while older releases stay MIT.
*Why it's worth a look:* A cheap way to run a security pass over the journal app and its Supabase setup before you ship it to the app stores.
Source: [GitHub](https://github.com/openhackai/OpenHack)

**thedotmack/claude-mem** — A persistent memory layer for Claude Code, at the top of GitHub's weekly trending list with about 124k stars. It uses Claude Code's lifecycle hooks to record what the agent reads, edits and runs. A second agent condenses that into notes, and the next session gets a compact index it can search over MCP. It installs as a Claude Code plugin and is Apache-2.0 licensed.
*Why it's worth a look:* It tackles the "every session starts from zero" problem on long-running side projects, though you should check what it stores before using it on private code.
Source: [GitHub](https://github.com/thedotmack/claude-mem)

**Jakubantalik/transitions.dev** — A UI motion kit for coding agents, with 66 CSS and React transitions (51 free), built-in `prefers-reduced-motion` handling, and agent skills you install with `npx skills add`. It also includes a "Motion Agent" that scores a codebase's animations from 0 to 100 and suggests fixes. About 8.4k stars.
*Why it's worth a look:* An easy way to make the PWA feel more like a native app before you wrap it in Capacitor, without hand-tuning easing curves.
Source: [GitHub](https://github.com/Jakubantalik/transitions.dev)

**NVIDIA/garak** — Nvidia's LLM vulnerability scanner, trending again with about 2.9k new stars this week. It probes a model or endpoint for prompt injection, jailbreaks, data leaks and toxic output.
*Why it's worth a look:* Worth running against any agent or chat feature you expose to users, such as AI summaries in the family journal.
Source: [GitHub](https://github.com/NVIDIA/garak)

**HKUDS/Vibe-Trading** — An open-source "personal trading agent" from HKU's data science lab, at about 44k stars with roughly 3.2k this week. It pulls market data together and runs agent-driven analysis and backtests.
*Why it's worth a look:* Useful ideas for the large-cap crash radar, such as data pipelines and signal backtesting. Treat its trading logic as an experiment, not a strategy.
Source: [GitHub](https://github.com/HKUDS/Vibe-Trading)
