**mjmirza/app-store-compliance** — A playbook of 128 App Store and Google Play rejection patterns, each with the relevant guideline and a fix, plus a guard script that scans your project before you submit. It also covers privacy manifests and tracks regulatory deadlines such as the EU AI Act and COPPA. It installs as a skill, an `/app-store-audit` command and a pre-submit hook for Claude Code, Codex, Cursor and others, and the hook can block a fastlane upload when it finds a critical risk. About 9.9K stars, with around 540 today. Note the license: new releases use a custom licence that is royalty-free under $20M annual revenue.
*Why it's worth a look:* run it on the native rewrite before your first submission so you catch privacy-manifest and HealthKit wording problems before a reviewer does.
Source: [GitHub](https://github.com/mjmirza/app-store-compliance)

**driceroland/Search** — A small, fast, quiet WebKit browser for macOS, written in about 42K lines of Swift 6. It uses SwiftUI for most views and AppKit for window behaviour. Features include split view, reading mode, ad blocking built on WKContentRuleList, and Chrome extensions through WKWebExtension. It has no third-party dependencies and includes MCP servers for agent-driven testing. MIT license, about 4.5K stars, top of today's Swift trending list.
*Why it's worth a look:* it is a large, current SwiftUI and AppKit app with no dependencies, and you can see how it lets an agent test the UI through MCP.
Source: [GitHub](https://github.com/driceroland/Search)

**HKUDS/CLI-Anything** — A generator that wraps existing software, such as GIMP, Blender or LibreOffice, in agent-friendly command-line tools with JSON output. It comes with CLI-Hub, a package manager for community-built CLIs. It works with Claude Code, Codex, Cursor, Copilot CLI and others. Apache-2.0, about 69K stars, with around 720 today.
*Why it's worth a look:* giving an agent a proper CLI is often more reliable than having it click through a GUI, so this is worth a look for any desktop tool in your build pipeline.
Source: [GitHub](https://github.com/HKUDS/CLI-Anything)

**google-labs-code/stitch-skills** — Agent skills for Google's Stitch design tool, used through the Stitch MCP server. They can create and edit designs, manage a `DESIGN.md` design system, pull designs out of existing code, and generate React or React Native code. They work in Claude Code, Codex, Gemini CLI, Cursor and Antigravity. Apache-2.0, about 15K stars, with around 570 today.
*Why it's worth a look:* it generates no SwiftUI, but the `DESIGN.md` approach is a useful way to give your coding agent consistent design tokens for the iOS app.
Source: [GitHub](https://github.com/google-labs-code/stitch-skills)

**sw33tLie/macshot** — A native macOS screenshot and screen-recording tool built with Swift and AppKit. It has scroll capture, 19+ annotation tools, automatic redaction of emails, phone numbers and API keys, OCR through Apple Vision, and MP4 or GIF recording with a trim editor. GPL-3.0, about 4.4K stars, on today's Swift trending list.
*Why it's worth a look:* use it for App Store screenshots and bug-report GIFs, and its redaction keeps API keys out of anything you share.
Source: [GitHub](https://github.com/sw33tLie/macshot)
