**cloudspannerecosystem/spannercg** — Google's Spanner code graph, open-sourced Dec 19. It indexes a repo's symbols, call paths and cross-repo dependencies into a graph and exposes it over MCP, so the agent queries the graph instead of grepping and re-reading files. Google reports up to 50% fewer tokens and 65% fewer tool calls in its own A/B tests. There are plugins for Claude Code and Codex, plus an npm CLI (`@google-cloud/spannercg`). It needs Cloud Spanner, or Spanner Omni running locally in Docker.
*Why it's worth a look:* A ready-made answer to "my agent burns tokens reading the codebase" on larger repos.
Source: [Google Cloud blog](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner)

**the-shop/mitnc** — The "MIT + NO CLAUDE" licence (MITNC-1.0), published Dec 19 in response to Anthropic's research block. It grants MIT-style terms to everyone except Anthropic, its crawlers, training pipelines and models, naming Claude and Claude Code explicitly. It passed 15k stars, and by Dec 20 more than 800 public repos had adopted it. It calls itself source-available rather than open source, and nobody knows yet whether it can be enforced.
*Why it's worth a look:* If libraries you depend on adopt it, it's unclear whether working on them with Claude Code is allowed, so watch your dependency licences.
Source: [OfficeChai](https://officechai.com/ai/developers-release-mit-no-claude-license-that-bars-anthropic-from-using-their-code-after-company-restricts-pretraining-research-in-new-models/)

**anthropics/rattle** — Anthropic's open-source (Apache-2.0) research language, about 27k stars. It looks like Rust but is dependently typed, and its programs ship with proofs that are checked all the way down to machine code. The repo includes Anthropic's own prover (AnTT) and a formal x86/Linux model. The language is built around AI-written code. Caveats: x86-64 Linux only, no maintenance, and building the compiler takes 4–6 hours and 32 GB of RAM.
*Why it's worth a look:* It shows where an AI lab thinks agent-written systems code is heading. It's for reading, not for production.
Source: [36Kr](https://eu.36kr.com/en/p/4118320614428935)

**Bndrwe/bob** — A 3D modelling, lighting and path-tracing engine built for agents (MIT). It is a single 1.15 MB dependency-free binary with an MCP server. The agent runs `bob spec` to learn its scripting language, writes a scene, and uses Bob's own checks (closed solid, holes, near-touching parts) to fix its mistakes. It exports PNG/GIF and GLB/STL/OBJ.
*Why it's worth a look:* A clean example of a tool designed for an agent to drive, with self-verification built in. You could also use it to make app icons or 3D assets.
Source: [GitHub](https://github.com/Bndrwe/bob)

**xzx34/PaperDraw** — A harness (Apache-2.0) in which Claude Code or Codex draws the figures and tables of LaTeX papers. Several model "artists" each draw a candidate, you pick one, and separate calls then refine, proofread and insert it. You install it by asking the agent to read `INSTALL.md`.
*Why it's worth a look:* The pipeline (parallel drafts, human pick, then separate refine and proofread calls, each with only the context it needs) is worth borrowing for your own Claude Code skills.
Source: [GitHub](https://github.com/xzx34/PaperDraw)
