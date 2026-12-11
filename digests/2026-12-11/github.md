**mksglu/context-mode** — A free local plugin that keeps large tool output out of a coding agent's context. It installs hooks, an MCP server and skills into Claude Code, sends big reads and fetches to a local sandbox, and stores the full output in a per-project SQLite search index (about 36k stars, +438 today; Elastic License 2.0).
*Why it matters:* It could make long Claude Code sessions and scheduled automations cheaper and slower to hit compaction, and it installs as a single plugin.
Source: [GitHub](https://github.com/mksglu/context-mode)

**hindsightai/hindsight** — An MIT-licensed agent memory system with retain, recall and reflect operations over separate memory banks. Each bank also works as an MCP server, and a companion package adds per-repo project memory to Claude Code (about 70k stars, +2,235 today, the top gainer on the daily chart).
*Why it matters:* It's a ready-made way to give your scheduled Claude automations memory that lasts between runs, so you don't have to build your own store.
Source: [GitHub](https://github.com/hindsightai/hindsight)

**MiniMax-AI/minimax-code** — An MIT-licensed open-source coding harness (`mcode` v0.8.5) with a terminal agent, a headless CLI, TypeScript and Python SDKs, and an editor protocol server. It also has subagents, plan and goal modes, MCP with OAuth, hooks, and sandboxed batched tool calls, and works with Anthropic, OpenAI or Gemini keys (3.1k stars, +201 today).
*Why it matters:* It's a readable, hackable harness you can compare with Claude Code, and its headless CLI and SDKs suit unattended automation jobs.
Source: [GitHub](https://github.com/MiniMax-AI/minimax-code)

**vercel/eve** — Vercel's open, filesystem-first framework for building agents. An agent is defined by an `instructions.md` file plus folders of typed tools, on-demand skills, MCP/OpenAPI connections, subagents, chat channels and cron schedules, scaffolded with `npx eve@latest init` (6.3k stars, trending in TypeScript; Apache-2.0).
*Why it matters:* Its built-in cron schedules and TypeScript-native skills and tools fit how you already set up scheduled Claude automations.
Source: [GitHub](https://github.com/vercel/eve)

**manaflow-ai/cmux** — A native Swift/AppKit macOS terminal built on libghostty, designed for running coding agents. Panes show a notification ring and sidebar tabs light up when an agent needs input, and it supports Claude Code hooks, teammate mode as native splits and session resume (29k stars, trending in Swift; GPL-3.0).
*Why it matters:* It helps a solo dev keep several Claude Code sessions going at once, and it's a real open-source SwiftUI/AppKit codebase to learn from before a Swift rebuild.
Source: [GitHub](https://github.com/manaflow-ai/cmux)
