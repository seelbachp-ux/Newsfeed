**anthropics/anthropic-sdk-rust** — Anthropic's official Rust SDK is now in public beta (`cargo add anthropic`, Apache-2.0). It covers the Messages API and Claude Managed Agents, with breaking changes still possible before 1.0. It replaces the old community 0.0.x crate.
*Why it's worth a look:* Handy if you want to write small, fast automation binaries or a VPS-side service for your scheduled tasks without a Python or Node runtime.
Source: [GitHub](https://github.com/anthropics/anthropic-sdk-rust)

**stablyai/orca** — An MIT-licensed "agent IDE" that runs a fleet of CLI agents on your own Claude Code or Codex subscriptions. Agents work in parallel git worktrees, with a coordinator splitting tasks, bots triggered from Slack, Linear or GitHub, diff review and PR drafting, and scheduled automations. There are desktop apps plus iOS and Android companion apps. It gained about 19.9k stars this week.
*Why it's worth a look:* A ready-made way to run several Claude Code sessions on your side projects at once and check on them from your phone.
Source: [GitHub](https://github.com/stablyai/orca)

**MiniMax-AI/minimax-code** — An open-source coding-agent harness (`mcode`, MIT): a TUI, a headless CLI for CI, TS and Python SDKs, MCP with OAuth, hooks, subagents, Plan Mode and auto-compaction. You can bring your own Anthropic, OpenAI or Gemini key. An accompanying paper claims Claude Code-level quality on 230 tasks with 57% fewer tokens, but that is the authors' own measurement. About 1.1k new stars this week.
*Why it's worth a look:* Worth reading to compare its harness design (sandboxed batching of tool calls, context reshaping commands) with Claude Code's, and to borrow ideas for your own skills and hooks.
Source: [GitHub](https://github.com/MiniMax-AI/minimax-code)

**Generated-Computers/GCPU** — An Apache-2.0 "OS for agents" that runs the model, tools and sandboxes entirely in GPU memory, so tool calls like bash, git or Python skip CPU round trips. It claims 1,000 isolated tool turns in 0.72s versus 94s with bwrap. An independent H100 test found it about 15% slower than vLLM at batch size 1, and heavy native builds and network tools aren't a good fit yet.
*Why it's worth a look:* An early look at where agent sandboxing might be heading. It's experimental, so watch it rather than adopt it.
Source: [GitHub](https://github.com/Generated-Computers/GCPU)

**BitterSecurity/Decepticon** — An autonomous red-team hacking agent (Python) that gained about 7.8k stars this week, alongside news of AI agents exploiting freshly patched appliances.
*Why it's worth a look:* Useful for testing your own Supabase and VPS-hosted PWAs the way an automated attacker would. Run it only against systems you own.
Source: [GitHub](https://github.com/BitterSecurity/Decepticon)
