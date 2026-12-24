**kalil0321/reverse-api-engineer** — An MIT-licensed tool (about 8.9k stars, ~850 today) that has a browser and a coding agent visit a website, records the network traffic and writes a typed API client in Python, TypeScript, Go and other languages. Claude is the default backend. v0.19.0 came out on Dec 23. It adds an isolated mode that strips credentials from the captured traffic and uses a local Ollama model to write the client. It can also generate a CLI and a read-only MCP server for each site.
*Why it matters:* An easy way to turn a site that has no API into an MCP tool or data source for your dashboards and scheduled automations.
Source: [GitHub](https://github.com/kalil0321/reverse-api-engineer/releases)

**vercel-labs/skills** — The open `npx skills` CLI for installing agent skills (about 44.9k stars). v1.12.1 (Dec 21) and v1.12.2 (Dec 22) settle on a shared `.agents/skills` directory for all agents and add a `skills migrate` command. They also add a risk-tier security audit that runs on `add`, `update` and `use`.
*Why it matters:* After this week's fake-skills malware campaign, the built-in audit and lock-file restores are a quick way to make skill installs safer.
Source: [GitHub](https://github.com/vercel-labs/skills/releases)

**nextlevelbuilder/ui-ux-pro-max-skill** — An MIT-licensed design skill (about 169k stars, ~1,250 today, among the top risers on GitHub). It gives the agent searchable UI styles, colour palettes, font pairings and UX rules, and it can generate a design system from a product description, with export to design tokens. It covers 22 stacks, including React, SwiftUI, React Native and Tailwind, and installs as a Claude Code plugin with `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill`.
*Why it matters:* It gives the journal PWA and a future SwiftUI app one consistent design system, rather than the default look Claude Code tends to produce.
Source: [GitHub](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

**xtool-org/xtool** — The MIT-licensed cross-platform Xcode alternative (about 19.6k stars, trending in Swift today) has new releases since it was featured on Dec 14. v2.0.0-beta.5 (Dec 21) compiles asset and string catalogs without a Mac and fixes Apple ID sign-in, and stable v1.26.0 carries the same sign-in fix. Beta.4 (Dec 18) fixes a security bug that left saved credentials readable on some shared Linux systems. It also replaces `xtool sdk` with `xtool xcode`, a breaking change.
*Why it matters:* Asset catalog support makes building a SwiftUI app on a Linux VPS more workable. If you installed beta.4 or earlier, update it because of the credentials fix.
Source: [GitHub](https://github.com/xtool-org/xtool/releases)

**google-gemini/gemini-skills** — Google's official Apache-2.0 skills for building with the Gemini API (about 7.9k stars, ~2.5k this week). They cover the API and SDKs (Python and TypeScript), embeddings and RAG, the Live API for real-time audio and video, and video generation. In Claude Code it installs with `/plugin marketplace add google-gemini/gemini-skills`.
*Why it matters:* If you use a cheap Gemini model for some of your automations, this gives Claude Code up-to-date context on Gemini's APIs.
Source: [GitHub](https://github.com/google-gemini/gemini-skills)
