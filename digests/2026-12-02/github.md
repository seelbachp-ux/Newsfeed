**allenai/dr-tulu2** — Ai2's new open deep-research agent, released Tuesday. A small 4B model searches the web, reads full pages through a "webterminal" tool and writes cited answers. It has a 128K context window and can make up to 150 tool calls per question. Ai2 reports it leads open research agents on nine of ten benchmarks, including BrowseComp and GAIA. It was trained with reinforcement learning in simulated search environments, called DR-Anything, so training cost nothing in search API fees.
*Why it's worth a look:* a research agent small enough to run on your own hardware, plus a reusable recipe for training agents without paying for live tool calls.
Source: [GitHub](https://github.com/allenai/dr-tulu2)

**meta/astryx** — Meta's open-source design system, now in beta, built on React 19 and StyleX. It has 150+ accessible components, theming, dark mode, templates and a CLI. `astryx init` writes its guide into `AGENTS.md` or `CLAUDE.md`, and the repo ships Claude and agent plugins so coding agents use the components correctly. MIT, about 34K stars, around 1.5K this week.
*Why it's worth a look:* it is web-only, but it shows how to make your own SwiftUI component set something an agent follows: one guide file, a CLI the agent can ask, and codemods.
Source: [GitHub](https://github.com/meta/astryx)

**FrizzleM/SideInstaller** — An on-device installer for SideStore and LiveContainer on iOS 27 that needs no computer. It handles pairing, provisioning and installation on the phone itself, using a free Apple account. About 2.5K stars, around 900 this week, top of the weekly Swift chart. It uses a custom non-commercial licence, it needs your Apple account credentials, and the README warns that sideinstaller.com is a fake site.
*Why it's worth a look:* it is useful to know how far free-account sideloading reaches on iOS 27 when you think about test distribution. Use your normal TestFlight and Xcode setup for real testers.
Source: [GitHub](https://github.com/FrizzleM/SideInstaller)

**firecrawl/firecrawl** — Web search, scraping and crawling built for agents. It now includes a one-line CLI setup for Claude Code and other agents, an MCP server, an `agent` endpoint that takes a plain prompt and returns structured data, and a local mode. AGPL-3.0 (SDKs are MIT), about 215K stars, with around 800 today.
*Why it's worth a look:* use it when an agent needs clean page content, for example pulling exercise databases or competitor App Store pages into structured JSON.
Source: [GitHub](https://github.com/firecrawl/firecrawl)

**jingyaogong/minimind** — Trains a 64M-parameter language model from scratch in about two hours on one RTX 3090, for roughly 3 RMB of rented GPU time. It covers the whole pipeline: pretraining, SFT, LoRA, DPO, RL (PPO and GRPO), tool use and distillation, all in plain PyTorch. Apache-2.0, about 74K stars, with around 700 today.
*Why it's worth a look:* building a model end to end over a weekend is the quickest way to understand what's happening inside the models your agents run on.
Source: [GitHub](https://github.com/jingyaogong/minimind)
