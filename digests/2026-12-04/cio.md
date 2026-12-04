**Berlin points at state actors over the supermarket refrigeration attacks** — Interior Minister Dobrindt said more than one hostile actor, possibly state-directed, may be behind the remote attacks that heated up refrigeration in supermarkets across Europe, Germany included. In France the attackers used flaws in older internet-connected Danfoss controllers, and Paris blamed Iran's Revolutionary Guards. The EU is preparing sanctions.
*Why it matters:* Store and plant OT such as cooling, HVAC and building controls is now a geopolitical target, so find every internet-facing controller and take it offline or put it behind a VPN.
Source: [heise online (dpa)](https://www.heise.de/news/Dobrindt-Staatliche-Akteure-hinter-Angriffen-auf-Supermaerkte-moeglich-11547067.html)

**IONOS posts a formal security advisory on its Public Cloud breach** — After almost a week of outages to VPN gateways, Managed Kubernetes and cloud servers, IONOS published a status-page advisory on 3 Dec confirming "unauthorized access to our public cloud". It has not said how the attackers got in, how many customers are affected or whether data was taken. Reports that admin credentials and VPN keys were stolen are unconfirmed.
*Why it matters:* If you use the German "sovereign" alternative to the hyperscalers, rotate VPN pre-shared keys, API tokens and kubeconfigs now, and check configurations for changes you didn't make, rather than wait for IONOS to disclose more.
Source: [BreachNews](https://breachnews.com/cyber-attacks/ionos-public-cloud-cyberattack/)

**NSA, CISA and BSI push for a fast move to post-quantum cryptography after undisclosed AI findings** — US agencies say AI labs shared new results that affect "some currently used" cryptographic methods, and they told operators to start with a crypto inventory. Amazon, Apple, Google, Microsoft, OpenAI, Anthropic and others backed the push. The BSI sees no immediate threat but says a final risk assessment is "currently hardly possible."
*Why it matters:* PQC moves from a roadmap topic to a budget topic for 2027, and the first step is an inventory of where your ERP, VPN, PKI and OT links use RSA or ECC.
Source: [heise online](https://www.heise.de/news/NSA-warnt-vor-KI-Entdeckungen-Militaer-soll-sofort-auf-Post-Quanten-umsteigen-11547147.html)

**AWS adds tools to find and control "shadow" AI agents** — AWS Continuum (gated preview) finds agents running without a security review across AWS, Azure and Google Cloud and flags agents with more access than they need. A separate service, Greenlight, enforces rules on what agents may do from outside the agent. It follows Microsoft's Agent 365 inventory.
*Why it matters:* Agent sprawl is becoming a governance and audit problem, and an inventory across clouds is the minimum you need before rolling out agents in business processes, whichever vendor's tool you use.
Source: [heise iX](https://www.heise.de/news/AWS-Continuum-prueft-Softwarepakete-und-erfasst-KI-Agenten-11548121.html)

**Critical JetBrains TeamCity flaw lets attackers hijack builds** — CVE-2026-136858 (CVSS 9.1) lets unauthenticated attackers who can reach a TeamCity On-Premises server pose as a build agent, steal secrets and alter build artifacts. It is fixed in 2026.1.7, 2026.2.3 and 2026.3, and a patch plugin exists for older versions. JetBrains knows of no attacks so far.
*Why it matters:* A compromised build server is a supply-chain entry point into your own software and your customers', so patch it and keep it off the open internet.
Source: [heise security](https://www.heise.de/news/JetBrains-TeamCity-Angreifer-koennen-durch-Luecke-Builds-manipulieren-11547802.html)

**Zurich Germany merges IT and customer service under its CIO** — CIO Jens Becker becomes Bereichsvorstand (division board member) for "Customer Service & IT" from 1 January 2027 and is tasked with stabilising systems and merging the two units.
*Why it matters:* This is another DACH example of the CIO taking over an operational business function, and a pattern to watch as AI agents blur the line between IT and service.
Source: [CIO.de](https://www.cio.de/article/4256199/zurich-cio-jens-becker-bringt-it-und-kundenservice-zusammen.html)
