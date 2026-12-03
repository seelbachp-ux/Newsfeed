"""
config.py — everything you'll want to tweak lives here.

This file is intentionally "just settings + prompts." The actual agent logic
is in digest.py. Keeping them apart means you can change *what* the agent
researches (here) without touching *how* it runs (there).
"""

# ── Model ────────────────────────────────────────────────────────────────
# Sonnet is far cheaper than Opus ($3/$15 vs $5/$25 per 1M tokens) and plenty
# smart for summarizing news. For rock-bottom cost use "claude-haiku-4-5"
# ($1/$5); switch back to "claude-opus-4-8" if you ever want maximum quality.
MODEL = "claude-haiku-4-5"

# ── Cost controls ────────────────────────────────────────────────────────
# Cap how many web searches Claude may run per beat (each costs ~$0.01).
# Keep this high enough that Claude can finish researching; too low and it
# runs out mid-research and writes a weak section.
MAX_SEARCHES_PER_BEAT = 6
# Effort controls how much Claude thinks / how many tools it uses.
# "low" is cheapest and fine for summaries; "medium"/"high" cost more.
EFFORT = "low"

# Prices per 1M tokens — used ONLY to print an estimated cost after each run.
PRICING = {
    "claude-opus-4-8":   {"in": 5.0, "out": 25.0},
    "claude-sonnet-4-6": {"in": 3.0, "out": 15.0},
    "claude-haiku-4-5":  {"in": 1.0, "out": 5.0},
}
WEB_SEARCH_COST = 0.01  # ~$10 per 1,000 searches

# ── Where the digest lands ───────────────────────────────────────────────
import os

# Files are first generated here — a plain folder the scheduler can always
# write to (no macOS privacy restrictions apply to it).
LOCAL_DIR = os.path.expanduser("~/ai-digest/output")

# ...then copied into this iCloud Drive folder, which syncs to your iPhone's
# Files app. iCloud is privacy-protected, so the SCHEDULED runs need Python
# to have "Full Disk Access" (one-time macOS setting) for this copy to work.
ICLOUD_DIR = os.path.expanduser(
    "~/Library/Mobile Documents/com~apple~CloudDocs/AI Digest"
)

# ── Voice for the audio version ──────────────────────────────────────────
# "" = use the macOS system default voice (always works).
# To hear the options:   say -v '?'
# Nicer voices (e.g. "Zoe (Premium)") can be downloaded in
# System Settings → Accessibility → Spoken Content → System Voice.
VOICE = ""  # e.g. "Samantha" or "Daniel" once you've confirmed it's installed

# ── Who this digest is for ───────────────────────────────────────────────
# Injected into every beat so Claude knows what "relevant to you" means.
# Edit this as your focus shifts — it's the single most powerful knob here.
PROFILE = """
The reader is a senior IT and transformation leader in Germany (Head of IT /
CIO level, retail background) who also builds his own side projects as a hobby
developer, mostly with Claude Code and AI agents. Current projects:
- a family journal web app (React + TypeScript PWA, Supabase, Cloudflare R2)
  that he wants to ship to iOS and Android via Capacitor;
- a workout-tracking app (PWA on a VPS, possible native SwiftUI rebuild later);
- small automations on scheduled Claude tasks, such as this digest, personal
  dashboards and a stock "crash radar" for very large companies.
At work level he follows enterprise IT: AI adoption in mid-sized companies,
SAP/ERP modernisation, digital production, IT security and IT operating
models. Privately he invests (broad index ETFs, AI stocks and IPOs, sharp
sell-offs in large caps). Use this as light background on the reader's
interests — but always follow each section's OWN task for what to include
(some sections cover unrelated topics like markets).
"""

# ── System prompt: the agent's standing instructions ─────────────────────
SYSTEM_PROMPT = f"""
You are a sharp, skeptical research assistant producing a short daily briefing.

{PROFILE}

Rules for every item you report:
- Only include items within the COVERAGE WINDOW stated at the very end of these
  instructions. If you can't confirm an item falls in that window, leave it out.
- Format each item as:
    **Headline** — one or two plain sentences on what it is.
    *Why it matters:* one short sentence.
    Source: a markdown link to the primary source.
- Rank by genuine significance, newest/most important first.
- Be concise. No hype, no filler, no "in today's fast-moving world" intros.
- If you genuinely find nothing noteworthy for a section, say so in one line.
- You have a LIMITED number of web searches. Use them efficiently, then write
  the digest from whatever you gathered. NEVER apologize, and NEVER mention
  search limits, rate limits, "max uses exceeded", or any tool errors in your
  output — the reader only wants the briefing, written from what you found.
Write in clean Markdown. Do not add a top-level title — the script adds that.
"""

# ── The beats: one research task per section of the digest ───────────────
# Each beat is just a name + a prompt. Adding a beat later = copy a dict,
# change the prompt. That's the whole "add a topic" workflow.
BEATS = [
    {
        "key": "ai",
        "title": "🤖 Latest in AI",
        "prompt": (
            "Search the web for the most important AI developments from the "
            "past week: new model releases, major company announcements, "
            "notable new tools, interesting startups/funding, and emerging "
            "trends. Give me the top 5–7."
        ),
    },
    {
        "key": "github",
        "title": "🐙 GitHub & open source",
        "prompt": (
            "Search for currently trending GitHub repositories and notable "
            "new open-source projects from the past week that are relevant "
            "to my side projects: Claude Code and AI agent tooling (skills, "
            "harnesses, MCP), React/TypeScript PWAs, Supabase, Capacitor and "
            "shipping a web app to iOS/Android, Swift/SwiftUI, and solo-dev "
            "workflows. Give me the top 5 with a one-line note on why each "
            "is worth a look."
        ),
    },
    {
        "key": "cio",
        "title": "🏢 Enterprise IT & CIO agenda",
        "prompt": (
            "Search for the most important enterprise-IT news that a Head of "
            "IT / CIO at a German mid-sized company (retail, consumer goods, "
            "manufacturing) should know about: AI adoption in companies "
            "(agents in business processes, copilots, governance, EU AI Act "
            "duties), SAP and ERP (S/4HANA migrations, ECC end of "
            "maintenance, RISE), digital production / Industry 4.0, major "
            "IT security incidents and NIS2/KRITIS, and notable CIO or IT "
            "organisation moves in the DACH region. Prefer German and "
            "European sources where they exist. Write the 'Why it matters' "
            "line from a CIO's point of view. Give me the top 4–6."
        ),
    },
    {
        "key": "reddit",
        "title": "📈 Reddit ticker radar",
        # `context` pulls live mention data first (see CONTEXT_PROVIDERS in
        # digest.py) and prepends it to this prompt.
        "context": "reddit_radar",
        "prompt": (
            "Above is live data on which stock tickers are spiking in mentions "
            "on Reddit (source: ApeWisdom). Pick the 4–5 most NOTABLE — favour "
            "big jumps in mentions vs 24h ago, not just the most popular. For "
            "each: ticker + company, the mention numbers (now vs 24h ago), then "
            "search the web for WHY it's getting attention right now (the "
            "narrative people are discussing) and the overall sentiment "
            "(bullish / bearish / mixed).\n"
            "This is an ATTENTION RADAR ONLY — describe what's being talked "
            "about. Do NOT give buy/sell advice, price targets, or "
            "recommendations. End the section with exactly this line:\n"
            "_Attention radar only — not financial advice. Do your own research._"
        ),
    },
]
