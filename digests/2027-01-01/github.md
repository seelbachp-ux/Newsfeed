**LayoutXML/Umber-Finch-check** — A small Python script that reads Claude Desktop's local logs and cache. It tells you whether Anthropic's hidden device checks (Umber Finch, Glistening Summit and the Sift fraud script) ran on your machine. It reads local files only, makes no network calls and does not print account IDs or chat titles. It doesn't cover claude.ai in the browser, the mobile apps or Claude Code. It was updated on Dec 31, and the author isn't affiliated with Anthropic.
*Why it's worth a look:* It takes two minutes to run on any Mac or PC where you use Claude Desktop. Run it soon, because the app clears old logs over time.
Source: [GitHub](https://github.com/LayoutXML/Umber-Finch-check)

**anomalyco/bleed** — A free design tool in the browser with no account: layout, photo editing and shaders on one canvas. It can copy designs out as React, Tailwind, HTML/CSS or SwiftUI code, and it opens `.fig` and `.psd` files. Any MCP client can connect to it and edit your file with permissions you set for a limited time, and you can undo a whole agent turn in one click. MIT licensed, about 1,200 stars since Dec 29.
*Why it's worth a look:* Claude Code could lay out screens for the family journal, and you could take SwiftUI code from the same design later for the workout app.
Source: [GitHub](https://github.com/anomalyco/bleed)

**boracomet/goatbase** — An open-source rebuild of Supabase in Go that runs as one program with PostgreSQL, or as a single SQLite file. The official self-hosted Supabase needs eleven containers. You keep using `@supabase/supabase-js` and point it at GoatBase. Auth, storage, realtime and row-level security work. Social login, MFA and Edge Functions need PostgreSQL. Apache 2.0, about 125 stars since Dec 29, and still early: migration from Supabase Cloud is untested.
*Why it's worth a look:* It could give you a cheap local or VPS copy of the journal's backend for tests. Don't treat it as a production replacement yet.
Source: [GitHub](https://github.com/boracomet/goatbase)

**ShintoKosei/apple-cross-action** — A GitHub Action and CLI that builds, signs and packages iOS apps on Linux or Windows without a Mac, with a `upload-testflight` step. It has ready-made builders for Xcode projects, Flutter and React Native. Capacitor isn't mentioned. TestFlight still needs your Apple Developer account, certificate and App Store Connect API key, and you must accept Apple's SDK licence. Apache 2.0, about 350 stars since Dec 26.
*Why it's worth a look:* The Capacitor iOS shell is a normal Xcode project, so this might let you ship TestFlight builds from GitHub Actions. Test it on a real iPhone first.
Source: [GitHub](https://github.com/ShintoKosei/apple-cross-action)

**HHAKOBIAN/claudus** — A free, open-source desktop app (macOS, Windows, Linux) that puts a graphical interface on the Claude Code you already have installed. It shows each agent and subagent step live, with a Run button, a review-and-commit view that never force-pushes, your existing linters, and several accounts side by side. MIT licensed, version 0.1, about 340 stars since Dec 28. The Windows installer isn't signed yet.
*Why it's worth a look:* When several agents run at once on your side projects, this makes them easier to follow than terminal tabs.
Source: [GitHub](https://github.com/HHAKOBIAN/claudus)
