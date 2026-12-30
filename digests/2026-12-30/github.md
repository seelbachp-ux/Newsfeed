**yetone/alma** — An AI agent harness and GUI for macOS, Windows, Linux, Android and iPhone (TestFlight beta). It is about 8.1k stars since it launched on Dec 24. Each running Claude Code, Codex or pi agent appears as a chat, with a flag when one needs your input, so you can answer from your desktop or your phone. It also has its own agent with skills, MCP, a built-in browser and local memory. MIT licensed.
*Why it's worth a look:* It lets you watch and steer your scheduled and long-running Claude Code sessions from your phone, without SSH.
Source: [GitHub](https://github.com/yetone/alma)

**cihataykas/talktofit-3d-exercises** — More than 680 exercises animated on a male and a female 3D body, at about 1.6k stars since Dec 23. It comes with ready-made players for the web (three.js), iPhone (Swift package, iOS 18, RealityKit) and Android (Jetpack Compose). Movements are small motion files rather than videos, and users can rotate the body, slow it down, isolate muscles and compare correct form with common mistakes. MIT licensed, including commercial use.
*Why it's worth a look:* It fits your workout app directly. The web player works in the current PWA, and the Swift package is ready for a later SwiftUI rebuild.
Source: [GitHub](https://github.com/cihataykas/talktofit-3d-exercises)

**movekit-dev/exercise-database** — An open exercise catalogue with 849 exercises in 13 languages, as JSON and CSV. It covers muscles, equipment, MET values and gym aliases. Coding agents can query it through a keyless MCP server listed in the official MCP registry, and it ships with an agent skill. The data is CC BY 4.0 (attribution required) and the scripts are MIT. The preview videos are watermarked and only for development: clean media and coaching text are sold separately.
*Why it's worth a look:* It gives your workout app clean exercise and calorie metadata to sit alongside the 3D library above. Read the media licence before shipping anything.
Source: [GitHub](https://github.com/movekit-dev/exercise-database)

**adaptyteam/paywall-expert** — A Claude Code skill from the subscription-SDK company Adapty for paywall and pricing decisions, at about 1.3k stars since Dec 24. It reviews paywall screenshots, judges A/B tests (it answers HOLD when the sample is too small), works out how many buyers a price rise can lose, and checks App Review rejection risks. You install it with `/plugin marketplace add adaptyteam/paywall-expert`. MIT licensed, but its benchmarks and checks cover Apple's App Store only.
*Why it's worth a look:* Useful before you put a subscription in the family journal's iOS build. Keep in mind the vendor sells paywall tooling.
Source: [GitHub](https://github.com/adaptyteam/paywall-expert)

**AgentlyLabs/OpenFactory** — Runs Claude Code, Codex, Grok and other agents from one terminal, at about 1.2k stars since Dec 24. One agent builds, another reviews, and a person approves the merge. It shows how much of each plan's five-hour and weekly limits you have used, and moves work to another account when one runs out. Tasks run in their own git worktrees and keep going after you close the terminal. Roles and workflows are plain files in the repo. MIT licensed.
*Why it's worth a look:* A ready-made builder-and-reviewer loop for solo development that uses the subscriptions you already pay for, instead of API keys.
Source: [GitHub](https://github.com/AgentlyLabs/OpenFactory)
