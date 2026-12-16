**DietrichGebert/ponytail** — A skill that makes coding agents "think like the laziest senior dev in the room." Before writing code, the agent works through a ladder of questions: does this need to exist, is it already in the codebase, does the standard library, a platform feature or an installed dependency cover it? Only then does it write the minimum code. It keeps validation, security and accessibility, and adds one small test for any logic that branches or handles money. It also adds `/ponytail-review`, `/ponytail-audit` and `/ponytail-debt` commands and works with Claude Code, Codex, Gemini and others. MIT licence, about 6.8k stars this week.
*Why it's worth a look:* It counters the code bloat agents produce. The authors' own Claude Code benchmark claims about 50% less code and 45% fewer tokens.
Source: [GitHub](https://github.com/DietrichGebert/ponytail)

**Nutlope/hallmark** — A design skill for Claude Code, Codex, Cursor and OpenCode that "refuses to look AI-generated." It reads the project, asks for real content instead of making it up, and builds and reviews the hero section first. It then lints the rendered page at eight screen widths and has a fresh subagent review it. You can choose from 50 visual themes or use it to audit an existing page. MIT licence.
*Why it's worth a look:* A quick way to make the family-journal PWA's screens look less like a generic AI-generated template.
Source: [GitHub](https://github.com/Nutlope/hallmark)

**heygen-com/hyperframes** — HeyGen's open-source "write HTML, render video" framework, built for agents. Each composition is an HTML file animated with GSAP, CSS, Lottie or Three.js. Headless Chrome renders it frame by frame and FFmpeg encodes it, so the same input always gives the same video. It ships a Claude Code plugin and skills that cover the whole loop from plan to render, plus about 450 reusable blocks. Apache-2.0 licence, top of today's TypeScript trending list.
*Why it's worth a look:* Claude Code could generate App Store preview clips or onboarding videos for your apps from plain HTML.
Source: [GitHub](https://github.com/heygen-com/hyperframes)

**koala73/worldmonitor** — A real-time global intelligence dashboard (geopolitics, shipping chokepoints, markets, country risk), written in Vanilla TypeScript with Vite and deck.gl. It also runs as a Tauri desktop app, a PWA and a terminal dashboard. It exposes a REST API and an MCP server, and you can self-host it with a one-line Docker install. AGPL-3.0 licence.
*Why it's worth a look:* A ready MCP data source and a good reference design for your own dashboards and the crash radar.
Source: [GitHub](https://github.com/koala73/worldmonitor)

**forcedotcom/sf-skills** — Salesforce's official library of agent skills and plugins, covering Apex, Flow, Lightning Web Components, Agentforce and more. It installs as a Claude Code plugin or with `npx skills add`. Apache-2.0 licence.
*Why it's worth a look:* Enterprise vendors are now shipping official Claude Code skills, a pattern worth watching for SAP and your own internal tools.
Source: [GitHub](https://github.com/forcedotcom/sf-skills)
