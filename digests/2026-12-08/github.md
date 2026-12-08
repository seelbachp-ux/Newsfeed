**openai/mcpfs** — Mounts one or more MCP servers as a read-only filesystem, using FUSE or virtio-fs. Resources and skills become plain files, and each tool becomes a shell command (Rust, created Dec 1, ~3k stars). OpenAI calls it a developer demo that is not production-ready.
*Why it's worth a look:* It's an interesting way to give agents MCP tools through ordinary Unix commands, which could fit scheduled automations like this digest.
Source: [GitHub](https://github.com/openai/mcpfs)

**sidharthrajaram/walle** — A macOS menu-bar app and skill that cleans up the snapshots, scratch clones, old worktrees and half-written git packs left behind by Claude Code and Codex. It uses your own agent to decide what is safe to delete and remembers your choices (Swift, MIT, created Dec 1).
*Why it's worth a look:* Heavy agent use can fill a Mac's disk by tens of GB a week. This fixes that without sending files to a third party.
Source: [GitHub](https://github.com/sidharthrajaram/walle)

**vercel-labs/tui** — A new Vercel Labs project for writing fast terminal apps in TypeScript that compile to native binaries (created Dec 5).
*Why it's worth a look:* You could build small CLIs for your automations or a terminal dashboard in the same TypeScript you use for your PWAs.
Source: [GitHub](https://github.com/vercel-labs/tui)

**wrong-nebula/sculta** — A 1.2 MB pure-Rust rewrite of headless Blender, built for AI agents, with a 3D modelling engine, a CLI and an MCP server. It is the week's breakout repo, with about 13k stars since Dec 2.
*Why it's worth a look:* It shows the current pattern: rebuild a heavy tool as a lean engine with MCP built in. It's worth studying if you want to make your own apps easy for agents to drive.
Source: [GitHub](https://github.com/wrong-nebula/sculta)

**xikhar/pixelcore** — An Agent Skill for making pixel-art games and animations (~1.6k stars since Dec 4).
*Why it's worth a look:* It's a compact, real example of the Agent Skills format, the same one in Monday's cross-vendor standards pledge. It's a useful template for your own Claude Code skills.
Source: [GitHub](https://github.com/xikhar/pixelcore)
