**lusor-ai/phone-cli** — A command-line tool and MCP server that lets coding agents drive real iPhones (iOS 27+, no Xcode needed), Android phones, emulators and simulators. Install it with `npm install -g phone-cli`. Agents can list devices, take screenshots and tap through apps. Local mode needs no account and no API key and sends no telemetry. MIT licensed, about 390 stars since Dec 25.
*Why it's worth a look:* Claude Code could click through the Capacitor build of your family journal on a real phone and report what breaks, without you tapping through it yourself.
Source: [GitHub](https://github.com/lusor-ai/phone-cli)

**Indosaram/openpeach** — Runs unmodified Capacitor, React Native/Expo, SwiftUI and Flutter apps in the browser, without a phone VM, and has an MCP server so agents can see and use the screens. The authors report that 34 of 35 test apps worked and that SwiftUI screens are under 0.5% different from the real thing, pixel by pixel. Still small (about 50 stars) and early. MIT licensed.
*Why it's worth a look:* It could give you quick previews of each pull request for both the Capacitor app and a later SwiftUI rebuild of the workout app. Check its results against a real device before you trust them.
Source: [GitHub](https://github.com/Indosaram/openpeach)

**every-app/openhawk** — An open-source alternative to PostHog: page views, events, SQL dashboards, error tracking and session replays, all stored in your own Cloudflare account. You keep the PostHog SDK and change two lines to switch. It claims about $14 a month at 5 million events, against $733 on PostHog Cloud. You can connect an agent and ask it where users drop off. About 630 stars since Dec 28.
*Why it's worth a look:* You already use Cloudflare R2, so this is a cheap way to add analytics and error tracking you host yourself to the journal and workout apps. The costs are the project's own estimates.
Source: [GitHub](https://github.com/every-app/openhawk)

**rileycx/better-microcopy** — A one-file agent skill for clearer button labels, dialogs and error messages. The agent reads the code behind each action before writing the text, for example "Export all 280 customers" instead of "Export". It is based on a review of 200 web and iOS screens. Install it with `npx skills add rileycx/better-microcopy`. About 360 stars since Dec 29.
*Why it's worth a look:* Cheap polish for the app-store builds. It matters most on delete, cancel-subscription and permission dialogs, where vague wording leads to bad reviews or App Review problems.
Source: [GitHub](https://github.com/rileycx/better-microcopy)

**zhinea/tinydroid** — Runs Android 11 apps on Windows, Linux or in the browser without a virtual machine, a bit like Wine for Android. The authors measured about 6 MB of RAM for one app, against about 3 GB in Android Studio's emulator. It is experimental, and some apps do not work. It is free for personal use and for solo developers, even for apps they sell, but companies need a paid licence. About 3.9k stars since Dec 28.
*Why it's worth a look:* A lightweight way to run your APK quickly on a VPS or in CI. Test on a real device before release, because the README itself says not every app works.
Source: [GitHub](https://github.com/zhinea/tinydroid)
