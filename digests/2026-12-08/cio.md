**Exchange Server zero-day under active attack, with no patch yet (CVE-2026-145693, CVSS 9.3)** — Microsoft's advisory of Dec 6 confirms attacks through Outlook on the Web on Exchange Server Subscription Edition, at every update level. Exchange 2016 and 2019 are out of support and will stay vulnerable. Exchange Online is not affected. The Emergency Mitigation service fixes SE servers running the June 2026 build or later automatically. Other servers need the EOMT script, which breaks some OWA calendar features. Expect follow-up work on today's Patch Day.
*Why it matters:* If you still run Exchange on-premises, check today that the mitigation is in place. Any remaining 2016/2019 servers are now an urgent problem.
Source: [heise online](https://www.heise.de/news/Microsoft-Exchange-Jetzt-handeln-Angreifer-nutzen-Zero-Day-Luecke-11551449.html)

**TeamViewer patches a critical, CVSS 10.0 remote-code-execution chain** — On Dec 7, TeamViewer released updates for all platforms of TeamViewer Remote, Tensor and ONE. The flaw lets an unauthenticated attacker run code remotely. There is no sign of exploitation so far. Until clients are updated, a server-side safeguard only accepts connections from partners that have connected to the device before.
*Why it matters:* TeamViewer runs on many support and shop-floor PCs, often outside central patching. Push the update through quickly, including to your service providers.
Source: [Borns IT-Blog](https://borncity.com/blog/2026/12/07/teamviewer-schliesst-kritische-schwachstellenkette-cve-2026-125690/)

**InterNetX (IONOS Group) confirms intruders changed customers' DNS records** — The Regensburg B2B registrar behind AutoDNS reported unauthorised access on Dec 7. DNS entries were briefly changed for some customers, and those customers were told by email. All auth codes are being reset, so domain transfers and logins are temporarily unavailable. This follows the security incident in IONOS's public cloud last week. Whether the two are linked has not been confirmed.
*Why it matters:* Many agencies and hosters manage company domains through AutoDNS. Check your DNS records and expect phishing that pretends to come from the provider.
Source: [Borns IT-Blog](https://borncity.com/blog/2026/12/07/internetx-meldet-cybervorfall-bei-autodns-7-12-2026/)

**LG Energy Solution halts production worldwide after a cyberattack** — The battery maker detected an attack on its IT and cloud systems early on Sunday, Dec 6. As a precaution it shut down all networks and every production site. Ransomware is suspected, and there is no restart date yet.
*Why it matters:* This shows how one attack on IT and cloud can stop every plant at once. It is worth testing whether your production can keep running when IT is cut off, and checking which suppliers depend on LGES cells.
Source: [Borns IT-Blog](https://borncity.com/blog/2026/12/07/lg-energy-solution-stoppt-weltweit-produktion-nach-cyberangriff/)

**SAP reshapes its finance organisation as a reported 10,000 job cuts loom** — Announced Dec 7 and effective February 2027: Sebastian Behrendt adds Investor Relations to Global Finance, and Alexandra Steiger leads a combined commercial-finance and CFO organisation and becomes CFO Germany. Both report to CFO Dominik Asam. This comes on top of Bloomberg's report that SAP plans to cut at least 10,000 roles in an AI-driven restructuring. SAP has not confirmed the figure.
*Why it matters:* Expect changes in your SAP contacts and partner teams while you plan migrations ahead of the end of ECC maintenance in 2027.
Source: [6ix (SAP release)](https://6ix.com/news/sap-expands-finance-leadership-roles-of-sebastian-behrendt-and-alexandra-steiger)
