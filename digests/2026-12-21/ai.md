**Anthropic: its next Opus model will refuse LLM pretraining research** — In a Dec 18 post, co-founder and Responsible Scaling Officer Sam McCandlish said the next Claude Opus will decline work on "LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes". In Anthropic's apps, blocked requests fall back to an earlier Claude model. Most RL and kernel work is not blocked, and Anthropic's internal research models are exempt. The company admits the filters will sometimes flag legitimate work. No release date has been given.
*Why it matters:* This is the first time a frontier lab has carved a whole research field out of its own public model. Developers pushed back within a day (see the GitHub section).
Source: [Interesting Engineering](https://interestingengineering.com/ai-robotics/anthropic-claude-restricts-llm-research-capabilities)

**Google ships Gemini Helium, replacing Hydrogen at the same price** — Launched Dec 18 in the Gemini API, AI Studio, the Gemini app and AI Mode. It costs $1.50 per million input tokens and $7.50 per million output tokens, with a 1M-token context. Google says it matches Hydrogen's top score while producing more than 40% fewer output tokens at default thinking.
*Why it matters:* Fewer output tokens at the same rate cuts the real cost of agent workloads. Coding and agent use is what Google is pitching it for.
Source: [Android Authority](https://www.androidauthority.com/google-introduces-gemini-helium-3748410/)

**OpenAI launches GPT-Live-1.2 with full-duplex video** — Released Dec 18. The voice model watches your camera or shared screen while it listens and talks, so you don't have to take turns. It is now the default voice for paid ChatGPT plans on iOS and Android. Developers get it in the API as `gpt-live-1.2`, with video sent over the same WebRTC connection as the audio. Free users get a lighter "Quip" variant without video.
*Why it matters:* Real-time "look at my screen and help" assistants are now a standard API feature, not a demo.
Source: [Android Authority](https://www.androidauthority.com/chatgpt-gpt-live-1-2-full-duplex-video-3748446/)

**Meta releases Muse Glimmer 1.5, a 30B open-weight model under Apache 2.0** — Released Dec 18. It is a dense multimodal model with a 1M-token context, and Meta says it runs coding agents on a single consumer GPU or a 32 GB Mac (the quantised weights are about 18 GB). Artificial Analysis scores it 31, the highest of any open-weight model under 40B parameters. The training data and code are not published.
*Why it matters:* A commercially usable, locally runnable model with agent-grade quality makes private, offline coding agents realistic on your own hardware.
Source: [Artificial Analysis](https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5)

**DeepMind's interpretability lead Neel Nanda quits for METR and warns of an "AI Chernobyl"** — Nanda resigned on Dec 18 after three years leading Google DeepMind's mechanistic interpretability team, and is joining the independent evaluator METR. He says labs have competitive "tunnel vision" and that development should slow down. He also said he is not a whistleblower. He is the second Google engineer this month to leave over safety concerns.
*Why it matters:* Together with Anthropic's research block, it shows that worry about the pace of AI is now coming from inside the labs.
Source: [Gizmodo](https://gizmodo.com/google-deepmind-engineer-resigns-warns-of-ai-chernobyl-2000854503)

**OpenAI: Codex is making far more of its own researchers' design decisions** — OpenAI says Codex made 16 times more research design decisions in November than in April, while overall usage grew about 8 times. A separate OpenAI report says its models wrote a working kernel for Etched's accelerator, a chip that wasn't in their training data, and reached 97% of peak hardware performance in 28 hours.
*Why it matters:* Agents are starting to decide what gets tested, not just run the tests. That is the kind of automated AI R&D that Anthropic's block is aimed at.
Source: [AI Weekly](https://aiweekly.co/alerts/openai-codex-design-decisions-up-16x-staff-unsure-43-of-time)
