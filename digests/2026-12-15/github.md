**mksglu/context-mode** — A local plugin that intercepts large tool outputs (file reads, fetches, curl) through hooks. It runs them in a sandbox and stores the full output in a per-project SQLite FTS5 index, so the agent only sees what it prints or searches for. The project reports a median of 99.4% of output bytes kept out of context. After compaction it restores a state snapshot of at most 2 KB. It works with Claude Code (`claude plugin marketplace add mksglu/context-mode`), Codex, Gemini CLI and eight others (JavaScript, Elastic License 2.0, ~40.6k stars, +5.0k this week).
*Worth a look:* Long Claude Code sessions on the journal app stay lean and survive compaction. Note that the license is source-available, not open source.
Source: [GitHub](https://github.com/mksglu/context-mode)

**garrytan/gstack** — Garry Tan's set of Claude Code skills for "agent-written code you can trust". `/review` hunts for bugs that pass CI but could break production, `/qa` tests a site, API or CLI in a real browser and adds regression tests, and `/gstack-ship` runs a multi-reviewer panel before opening a PR. A `PreToolUse` hook warns on or blocks destructive shell commands. It installs into `~/.claude/skills` or through the plugin marketplace. The Dec 2 release trimmed the defaults to a lean "Core-10" set of skills (TypeScript/Bun, MIT, ~144k stars, +1.3k this week).
*Worth a look:* The destructive-command guard alone is worth having for unattended runs like your scheduled tasks.
Source: [GitHub](https://github.com/garrytan/gstack)

**hindsightai/hindsight** — An agent memory system built around retain, recall and reflect. An LLM extracts facts and entities into memory banks, one per user, agent or project. Recall combines vector, keyword, graph and time-range search, and reflect reasons over stored memories. Each bank exposes an MCP endpoint, and a one-line installer adds per-repo memory for Claude Code. Storage is PostgreSQL with pgvector (Python, MIT, ~73.4k stars, +8.3k this week).
*Worth a look:* It runs on the same Postgres and pgvector stack Supabase provides, so it could back a "remember this family" feature in the journal app or give your agents long-term memory.
Source: [GitHub](https://github.com/hindsightai/hindsight)

**thesysdev/openui** — An "open standard for generative UI": you define a component library, generate a system prompt from it, and the model streams OpenUI Lang, which renders progressively as it arrives. The project says this uses up to 67% fewer tokens than JSON. It has first-party React packages (`@openuidev/react-lang`, `react-headless`, `react-ui`) plus Vue, Svelte, Angular, SwiftUI and Jetpack Compose runtimes (TypeScript, MIT, ~23.8k stars, +3.6k this week).
*Worth a look:* It is a clean way to let an LLM build parts of a UI, such as workout summaries or journal recaps, from your own React components, with a SwiftUI path if you go native later.
Source: [GitHub](https://github.com/thesysdev/openui)

**magnitudedev/magnitude** — An inference engine that splits a model across GPU memory, system RAM and SSD, and prefetches the mixture-of-experts layers the GPU will need next. It tunes kernels for your chip and pairs each model with a draft model for speculative decoding. It runs any supported GGUF model on Apple Silicon, NVIDIA, AMD, Intel or CPU only, with macOS installers (Rust, Apache-2.0, ~19.8k stars, +8.4k this week, the fastest-rising repo on GitHub this week).
*Worth a look:* Large open-weight models on a Mac mini become realistic for private, token-free tasks, such as summarising journal entries locally.
Source: [GitHub](https://github.com/magnitudedev/magnitude)
