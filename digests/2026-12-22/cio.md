**Ivanti takes its whole cloud ITSM service offline after stolen integration credentials are abused** — On Dec 21, Ivanti suspended all of its cloud IT Service Management environments. A database holding credentials that customers had stored for connections between ITSM and other services was compromised. Microsoft tracks the activity as Storm-3429. It says the attackers used the stolen app credentials to search mailboxes and set up persistent access, without any interactive sign-ins, and that the campaign was automated with an "agentic offensive framework". Ivanti says only a few customers may be affected and it does not currently suspect a zero-day.
*Why it matters:* If you run Ivanti ITSM, rotate every secret it held now and check Entra ID service-principal sign-ins and newly added app credentials. Then look at how broad the permissions are on all your SaaS integrations.
Source: [Borns IT-Blog](https://borncity.com/blog/2026/12/21/angriffe-auf-ivanti-it-service-management-20-21-12-2026/)

**Breach at the review platform Yotpo exposes customer data of IKEA, Caseking and other retailers** — Attackers downloaded data from Yotpo, a widely used service for collecting customer reviews. Ingka (IKEA) confirmed on Dec 17 that data had left the provider's systems. IKEA Singapore lists names, email addresses, reviews and order numbers. Berlin hardware retailer Caseking says names and email addresses of reviewers are affected, and it has ended its contract with Yotpo.
*Why it matters:* Small marketing plug-ins in your web shop are a data-protection risk too. Check which shop add-ons hold customer data, and whether your contracts with them require notice of incidents.
Source: [heise online](https://www.heise.de/news/Datenlecks-bei-IKEA-mydealz-Yodeck-Eurostar-und-Native-Instruments-11567912.html)

**Critical Samba flaw leaks the admin password hash, and the default setup is vulnerable** — CVE-2026-125632 (CVSS 9.8), published Dec 21, affects every Samba version since 3.4.0 with default settings. An attacker without a login can pull the administrator's password hash from server memory. Versions 4.25.4, 4.24.11 and 4.23.15 fix it, along with 14 other bugs, some of which allow a domain takeover.
*Why it matters:* Samba runs on many NAS boxes, file servers and appliances in plants and stores. Patching alone is not enough: change admin passwords and reset krbtgt twice in Samba AD domains.
Source: [Borns IT-Blog](https://borncity.com/blog/2026/12/21/samba-schwachstelle-cve-2026-125632/)

**Attacks on Mitel MiCollab and Acronis backup plug-in confirmed; CISA lists ten flaws as exploited** — CISA added eight MiCollab flaws (up to CVSS 9.9, some exploitable without a login) and two in the Acronis Backup plug-in for cPanel/WHM to its exploited-vulnerabilities list on Dec 18. Mitel confirmed attacks on Dec 17. MiCollab 10.3 HF1 and Acronis build 1.9.3.1039 fix the bugs.
*Why it matters:* Unified-communications servers often sit at the network edge and get overlooked in patch cycles. Make sure MiCollab is patched before the holiday skeleton crew takes over.
Source: [heise online](https://www.heise.de/news/Angriffe-auf-Schwachstellen-in-Mitel-MiCollab-und-Acronis-Backup-11567506.html)

**ECB supervisor tells households to keep cash on hand as bank cyber incidents double** — ECB supervisory board member Anneli Tuominen told Handelsblatt on Dec 21 that banks reported 90 cyber incidents to the ECB in 2026, up from 45. She expects more outages while banks rush out security fixes, and says things got markedly worse after AI models that exploit flaws quickly appeared in April.
*Why it matters:* Plan for payment and banking outages in your business-continuity setup, from card terminals in stores to payment runs and payroll.
Source: [heise online](https://www.heise.de/news/EZB-Bankenaufsicht-raet-wegen-Cyberangriffen-zu-einem-Bargeldvorrat-11568676.html)

**Deutsche Telekom plans an "AI gigafactory" in Schweinfurt** — Telekom and the state of Bavaria signed a letter of intent on Dec 21 for a large AI data centre on the former US Army Conn Barracks site. A first, smaller stage is due to go live in 2027. Telekom will apply by Dec 30 for the EU's multi-billion-euro AI gigafactory programme. No cost figures were given.
*Why it matters:* It adds a German-hosted option for AI compute under EU law. That helps if your works council or legal team insists on sovereign hosting for AI in core processes.
Source: [heise online](https://www.heise.de/news/Telekom-will-erste-KI-Gigafactory-in-Bayern-bauen-11567894.html)
