**microsoft/FreeHand** — A minimal coding-agent harness from Microsoft Research. It has a prompt of about 200 words, one `bash` tool, a memory file the model edits itself, and a meter for context, cost and time. In the authors' own tests on frontier models, it beat the Codex, Claude Code and Gemini CLI harnesses in all 11 settings, by about 5 points on average at 49% lower cost. With weaker models it lost. It works with OpenAI, Anthropic or any OpenAI-compatible API, is MIT licensed, and is in alpha. It has no sandbox, so run it in a container.
*Why it's worth a look:* evidence that a thinner harness can beat a heavier one, and a small codebase you can read in an evening to understand how agent loops work.
Source: [GitHub](https://github.com/microsoft/FreeHand)

**allenai/molmoweb** — Code for Ai2's MolmoWeb 2 visual browser agents, released Wednesday. The models come in three sizes, from 4B to 27B, built on Qwen3.5. The release includes training code, the data pipeline, about 34K browsing trajectories and the evaluation harness. Weights are on Hugging Face.
*Why it's worth a look:* a complete open recipe for training an agent that uses screens, from supervised training to RL on live websites with a model judge.
Source: [GitHub](https://github.com/allenai/molmoweb)

**FrontierCS/FrontierCS-2** — The open part of Berkeley's new benchmark that tests whether agents can beat published research code. It contains 48 of 150 planned tasks, plus evaluators and judges. It runs locally in Docker with a reference agent, and you can plug in Codex or Claude Code. CC BY 4.0, about 100 stars, launched Wednesday.
*Why it's worth a look:* a harder, more realistic test than SWE-style benchmarks if you want to compare agent setups on your own budget.
Source: [GitHub](https://github.com/FrontierCS/FrontierCS-2)

**Saffsanity/sill** — A native Swift app that streams any Mac window to an iPhone or iPad. Touch, Apple Pencil, trackpad and keyboard input is sent back to the Mac. It uses ScreenCaptureKit, HEVC via VideoToolbox and TLS 1.3, and connects over Bonjour, USB, peer-to-peer Wi-Fi or Tailscale, with no account. Apache-2.0, about 5.3K stars and still on the daily Swift trending list.
*Why it's worth a look:* a clean real-world example of ScreenCaptureKit, VideoToolbox and Network.framework working together, and handy for checking an Xcode or agent session from the couch.
Source: [GitHub](https://github.com/Saffsanity/sill)

**elementalsouls/Claude-BugHunter** — A Claude Code plugin with 85 skills and 16 slash commands for authorised bug bounty and pentest work. It covers vulnerability classes such as IDOR, SSRF and auth flaws, and includes triage and report-writing gates. Code is MIT, content CC BY 4.0. It was the top daily gainer on GitHub with about 1.6K new stars. It is only for assets you own or are authorised to test.
*Why it's worth a look:* pointed at your own API before you leave the VPS, it acts as a structured security checklist. It is also a good example of a large, well-organised skill bundle.
Source: [GitHub](https://github.com/elementalsouls/Claude-BugHunter)
