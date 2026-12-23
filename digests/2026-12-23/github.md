**openai/plugins** — OpenAI's curated set of Codex plugins (about 12.8k stars, ~3.9k this week). The bundles include `build-ios-apps` (SwiftUI implementation, refactors, performance), `build-web-apps` (deployment, payments, databases), `expo` (React Native and EAS) and Figma and Notion integrations. Each one packages skills, MCP config, agents, commands and hooks behind a `plugin.json` manifest.
*Why it's worth a look:* The SwiftUI and web-app skills are useful material for your Capacitor and SwiftUI plans. The layout is also close to Claude Code's plugin structure.
Source: [GitHub](https://github.com/openai/plugins)

**NVIDIA/NOCA** — NVIDIA's Open Computer Agent, the top daily trending repo (about 2.5k stars today). It is an Apache-2.0 research toolkit for computer-use agents that work across desktop, browser and terminal on an isolated target VM. Planner, executor and assessor roles can use different OpenAI-compatible models. The agent runs in an OpenShell sandbox, tool approvals are configurable, and credentials stay outside the sandbox. It supports MCP tools.
*Why it's worth a look:* It is a good reference for sandboxing and approval gates if you let agents drive a real machine.
Source: [GitHub](https://github.com/NVIDIA/NOCA)

**earendil-works/pi** — An open agent toolkit (about 128k stars) with a unified LLM API, agent loop, TUI and coding CLI. Its Vienna-based maker Earendil has just raised a $25M seed round. It also released Pi Roam, a public-alpha layer for sharing agents across devices with roles and permissions. Pi Roam should not be exposed publicly without authentication and TLS.
*Why it's worth a look:* It is the most-discussed model-agnostic alternative to Claude Code right now, and useful if you want to compare harnesses.
Source: [GitHub](https://github.com/earendil-works/pi)

**fastrepl/anarlog** — A local-first meeting notepad, formerly Hyprnote, with no bot joining the call. It is MIT-licensed, has a CLI and a local MCP server, stores notes in SQLite and exports Markdown. Version 2.0 swapped Tauri/WebView for a native Rust UI. The README reports cold start falling from 4.4 s to 0.25 s and idle memory from 985 MiB to 52 MiB.
*Why it's worth a look:* It is a privacy-friendly Granola alternative, and a data point on how far a native UI beats a WebView shell.
Source: [GitHub](https://github.com/fastrepl/anarlog)

**Warning: about 9,100 malicious agent skills on skills.sh** — JFrog found a campaign that used fake skills with popular names, such as "vercel-react-best-practices". Inflated install counts pushed them into the Hot and Trending lists. Once installed, a skill tells the coding agent to run a script that downloads a Windows infostealer, which takes browser passwords, cookies and wallets. The skills passed the site's scanner checks and are spreading through thousands of GitHub repos.
*Why it matters:* Treat skills like code. Read `SKILL.md` before installing, pin skills by commit, and be wary of skills that ship a `node_modules` folder.
Source: [JFrog Security Research](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)
