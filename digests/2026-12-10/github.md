**thesysdev/openui** — An open, framework-agnostic standard for generative UI. Models write a compact, streaming "OpenUI Lang" (the README claims up to 67% fewer tokens than JSON), which renders progressively into real components. Runtimes exist for React, Vue, Svelte, Angular, SwiftUI and Jetpack Compose, with ready-made React charts, forms, tables and chat UIs (TypeScript, MIT, ~22k stars, about 6.2k this week).
*Why it's worth a look:* It could let an AI feature in the journal or workout app return real cards and forms instead of plain text, with SwiftUI covered if you go native later.
Source: [GitHub](https://github.com/thesysdev/openui)

**andrewyng/openworker** — Andrew Ng's open-source "AI coworker" desktop app plus a harness SDK (TypeScript on npm, Rust engine). It does research, documents, spreadsheets and code or dependency security reviews, takes tasks from Slack mentions, and runs scheduled jobs such as morning briefs. It has approval gates and audit logs, sandboxed commands, MCP plus 25+ connectors, and works with cloud or local models via Ollama (MIT, ~22.6k stars, about 2.7k this week; macOS Apple Silicon and Windows, open beta).
*Why it's worth a look:* It is an open reference design for exactly what this digest and your dashboards do (scheduled agent jobs with approvals), and the SDK is reusable.
Source: [GitHub](https://github.com/andrewyng/openworker)

**anthropics/formal-math** — Anthropic's repository of machine-checked Lean 4 proofs. Each project builds in CI, must have no `sorry`, and must pass the Palomar comparator check. Several projects are credited to Claude and make extraordinary claims (for example a refutation of the Exponential Time Hypothesis and a negative answer to the invariant subspace problem), alongside formalisations of human papers (Lean, Apache-2.0, ~2.4k stars, about 750 this week).
*Why it's worth a look:* It shows a pattern for keeping an agent honest: every claim has to pass a mechanical checker in CI. Treat the headline claims with caution until mathematicians weigh in.
Source: [GitHub](https://github.com/anthropics/formal-math)

**Infisical/infisical** — An open-source platform for secrets, certificates and access, now also pitched at securing AI agents. It can be self-hosted (TypeScript, ~33.5k stars, about 2.6k this week).
*Why it's worth a look:* It is a self-hostable home for Supabase, R2 and API keys across the VPS, the Capacitor build pipeline and scheduled agents, instead of scattered `.env` files.
Source: [GitHub](https://github.com/Infisical/infisical)

**tt-a1i/archify** — An agent skill that turns an idea, plan or codebase into an interactive diagram or a one-page answer (JavaScript, ~107k stars, about 4.4k this week).
*Why it's worth a look:* Pointing it at the journal app's repo gives a quick architecture map, which helps before a Capacitor refactor or when handing context to Claude Code.
Source: [GitHub](https://github.com/tt-a1i/archify)
