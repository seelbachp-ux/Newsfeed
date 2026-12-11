**NemesIIS: thousands of IIS servers already compromised** — Exploitation of CVE-2026-142748 (CVSS 9.8) began on Dec 9. It is a pre-auth RCE that needs one HTTP request and hits classic ASP.NET on .NET Framework under IIS, Windows Server 2012–2025. By Dec 10, 21:16 UTC, Huntress counted 3,247 affected servers in about 2,945 organisations, with webshells, cryptominers and theft of ASP.NET machine keys. CISA has added it to KEV, and the fix is the Dec 8 .NET Framework update plus a reboot.
*Why it matters:* patching after compromise is not enough here, so every internet-facing IIS/ASP.NET app (shop backends, portals, legacy line-of-business apps) needs the update, a reboot, a webshell hunt and a machine-key rotation.
Source: [Huntress](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet)

**Nestlé confirms data breach, faces reported $80m extortion** — On Dec 10 Nestlé confirmed that unauthorised parties accessed data on employees, consumers and business partners. It says it began investigating on Dec 7 and that operations are not affected. A group calling itself Emperador claims 51 GB of data and has reportedly demanded $80m with a deadline around Dec 26. Nestlé has not confirmed the demand.
*Why it matters:* this is a direct peer in consumer goods, and as a supplier, customer or partner your company may need to check what data you share with Nestlé and watch for follow-up phishing using that data.
Source: [Reuters via onvista](https://onvista.de/news/2026/12-10-cyberangriff-bei-nestle-unbefugte-greifen-auf-unternehmensdaten-zu-0-20-26590039)

**HashiCorp takes HCP Terraform offline after intrusion** — The IBM subsidiary suspended its hosted Terraform service after finding unauthorised access. This came days after a separate breach of its CI/CD pipeline that reportedly exposed signing and release credentials. As of Dec 10 there was no restoration date, and HashiCorp has not said whether customer state or secrets were taken. Self-managed Terraform and Vault are said to be unaffected.
*Why it matters:* if your infrastructure or cloud deployments run through HCP Terraform, they are stalled right now, and you should assume the cloud credentials stored there need rotating and that providers should be pinned.
Source: [Help Net Security](https://www.helpnetsecurity.com/2026/12/10/hashicorp-hcp-terraform-breach-service-suspended/)

**F5 BIG-IP APM zero-day under attack, BSI warns** — CVE-2026-145717 (CVSS 9.3) allows unauthenticated remote code execution on BIG-IP APM 17.1.x, 17.5.x and 21.1.0 when a VDI profile is configured. F5 published hotfixes and indicators of compromise on Dec 9. BSI/CERT-Bund warned that evening, and the city of Halle shut down public online services as a precaution.
*Why it matters:* remote-access gateways are the front door, so a second appliance zero-day in the same week calls for hotfixing and a compromise check now, not in the next maintenance window.
Source: [Borns IT-Blog (BSI warning)](https://borncity.com/blog/2026/12/10/bsi-warnt-f5-big-ip-apm-0-day-schwachstelle-cve-2026-145717-wird-aktiv-ausgenutzt/)

**Swiss ERP vendor Abacus hit by ongoing cyberattack** — On Dec 10 Abacus Research said it faces an ongoing attack that it describes as AI-assisted. It took internal servers offline, and customers' e-business and EDI services are unavailable. The vendor says its ERP software itself is not affected. The case follows other recent Swiss incidents, including Nestlé, Ricardo and Publica.
*Why it matters:* for DACH firms on Abacus, EDI with retail and suppliers is down, and the case shows that ERP vendors' cloud services belong in NIS2 supply-chain risk planning.
Source: [Swiss IT Magazine](https://itmagazine.ch/artikel/88689/Abacus_von_Hackerangriff_betroffen.html)
