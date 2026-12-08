# Day 06: Web Application Attacks (OWASP Top 10) & Platform Vulnerabilities

**Navigation:** [[Day 05 - Memory, Software & System Vulnerabilities|◀ Previous Day]] | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | [[Day 07 - Malware Types, LOLBins & Core Ports Drill|Next Day ▶]]  
**Exam Alignment:** Domain 2: Threats, Vulnerabilities & Mitigations • CompTIA Objective: **2.3 Explain various types of vulnerabilities (Web, Hardware, Virtualization, Cloud, Supply Chain, Misconfiguration, Mobile & Zero-Day)**

---

## 🎯 Day 06 Goals & Overview
Welcome to Day 06—completing **Objective 2.3 (Vulnerability Types & Exposures)**! Today covers every remaining vulnerability class across the modern enterprise stack: **Web Application Attacks** (SQLi, Stored/Reflected/DOM XSS, CSRF, SSRF, Directory Traversal, XXE), **Hardware & Firmware** (UEFI rootkits, EOL/EOSL, Spectre/Rowhammer), **Virtualization** (VM Escape, Resource Reuse, VM Sprawl), **Cloud** (Shared Responsibility, public buckets, CSPM/CASB, IMDSv2), **Supply Chain** (SCA, Dependency Confusion, Hardware Interdiction), **Misconfigurations**, **Mobile Devices** (Side Loading, Jailbreaking, Rooting, MDM), and **Zero-Day Vulnerability Disclosure & Defenses**.

- [ ] Watch today's assigned Professor Messer YouTube modules (Videos #031 through #039).
- [ ] Review each video's dedicated deep-dive study note in `Day 06 - Deep Dives/`.
- [ ] Read and annotate the core Domain 2 vault note:
  - [[02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.3 - Vulnerability Types & Exposures|2.3 Vulnerability Types & Exposures]]
- [ ] Import and drill today's expanded Anki flashcard deck: `Anki Decks/Daily Decks/Day06_Web_Application_Attacks_OWASP_Top_10.tsv` (61 cards).
- [ ] Complete the self-check recall challenge at the bottom of this note.

---

## 📺 Professor Messer Video Modules & Detailed Study Notes

Each video below links directly to its **YouTube stream** (preserving course playlist order) and its corresponding **in-depth study note**:

| Video # | Title & Topic | Watch Video | In-Depth Module Note | Core Focus |
| :---: | :--- | :---: | :--- | :--- |
| **031** | **SQL Injection (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=qFUOLkEk8AQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=31) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 031 - SQL Injection - Syntax, Union-Blind SQLi & Parameterized Queries\|Video 031 Study Guide]] | `' OR '1'='1' --`, Error/UNION/Blind SQLi, Parameterized Queries (Prepared Statements), Directory Traversal, XXE, WAF. |
| **032** | **Cross-site Scripting (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=PKgw0CLZIhE&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=32) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 032 - Cross-Site Scripting - Stored, Reflected, DOM XSS, CSRF & SSRF\|Video 032 Study Guide]] | Stored vs Reflected vs DOM XSS, Output Encoding, CSP, `HttpOnly`, CSRF (Anti-CSRF tokens + `SameSite`), SSRF (`169.254.169.254`). |
| **033** | **Hardware Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=TaTaEvqjjDM&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=33) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 033 - Hardware Vulnerabilities - Firmware, EOL-EOSL & Legacy Systems\|Video 033 Study Guide]] | UEFI/BIOS firmware rootkits, Secure Boot + TPM, EOL vs EOSL, Legacy OT/ICS compensating controls, Spectre/Meltdown, Rowhammer. |
| **034** | **Virtualization Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=t2JrPrzRDLA&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=34) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 034 - Virtualization Vulnerabilities - VM Escape, Resource Reuse & Hypervisors\|Video 034 Study Guide]] | Type-1 vs Type-2 hypervisors, VM Escape, Resource Reuse (RAM scrubbing), VM Sprawl, Snapshot patch rollback, Container Escape. |
| **035** | **Cloud-specific Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=V2DCYO-sWRQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=35) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 035 - Cloud-Specific Vulnerabilities - Shared Responsibility, APIs & Misconfigured Storage\|Video 035 Study Guide]] | Shared Responsibility (IaaS/PaaS/SaaS), public S3 buckets, insecure APIs, IAM keys, IMDSv2, CSPM vs CASB. |
| **036** | **Supply Chain Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=WqvCJLpwExY&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=36) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 036 - Supply Chain Vulnerabilities - Service Providers, Hardware & Dependencies\|Video 036 Study Guide]] | Service providers (MSPs), software dependencies (SCA, SBOM, Dependency Confusion), Hardware Interdiction, vendor audits. |
| **037** | **Misconfiguration Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=NBKzlUqzVmE&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=37) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 037 - Misconfiguration Vulnerabilities - Default Creds, Open Permissions & Unsecured Services\|Video 037 Study Guide]] | Default credentials, open ports, over-permissive ACLs, unencrypted protocols, verbose errors, Open Redirects, IaC & baselines. |
| **038** | **Mobile Device Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=DRfAwwdzYpU&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=38) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 038 - Mobile Device Vulnerabilities - Sideloading, Jailbreaking & Rooting\|Video 038 Study Guide]] | Side Loading, Jailbreaking (iOS) vs Rooting (Android), broken sandboxing, MDM/UEM, Containerization & Selective Wipe. |
| **039** | **Zero-day Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=FDFxGLnZtoY&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=39) | [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 039 - Zero-Day Vulnerabilities - Discovery, Exploit Markets & Compensating Defenses\|Video 039 Study Guide]] | Zero-Day Vulnerability vs Exploit vs Attack, Coordinated Disclosure, Bug Bounties, Behavioral EDR, Virtual Patching, CISA KEV. |

---

## 🧠 High-Yield Concept Synthesis

### 1. Web Application Attacks Master Matrix

| Attack | Target / Exploited Trust | Exam Indicator / Payload | #1 Primary Defense |
| :--- | :--- | :--- | :--- |
| **SQL Injection (SQLi)** | Backend SQL database | `' OR '1'='1' --`, `UNION SELECT` | **Parameterized Queries (Prepared Statements)** |
| **XSS (Stored / Reflected / DOM)** | Victim's web browser (trust in site) | `<script>...</script>`, cookie theft | **Output Encoding**, Input Sanitization, **CSP**, `HttpOnly` |
| **CSRF (XSRF)** | Site's trust in victim's authenticated browser | Hidden cross-site auto-submitting form | **Anti-CSRF Tokens** + **`SameSite`** cookies |
| **SSRF** | Internal network's trust in backend server | Backend fetches `http://169.254.169.254` | **URL Allowlisting**, block private IPs, **IMDSv2** |
| **Directory Traversal** | Web server filesystem outside web root | `../../../../etc/passwd`, `..\..\win.ini` | Canonical path validation & chroot/allowlist |
| **XXE Injection** | Misconfigured XML parser | `<!ENTITY xxe SYSTEM "file:///...">` | Disable external entities (DTDs) in XML parser |

---

### 2. Platform & Infrastructure Vulnerabilities At-a-Glance

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                     PLATFORM VULNERABILITY QUICK MAP                         │
├───────────────────────┬──────────────────────────────────────────────────────┤
│ HARDWARE / FIRMWARE   │ • UEFI Rootkits survive disk wipe ──► Secure Boot    │
│                       │ • EOL (stopped selling) vs EOSL (no patches ever)    │
│                       │ • Spectre/Meltdown (CPU) & Rowhammer (DRAM bit flip) │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ VIRTUALIZATION        │ • VM Escape: Guest breaks out to Hypervisor          │
│                       │ • Resource Reuse: Unzeroed RAM leaks to next VM      │
│                       │ • Snapshots: Reverting re-introduces patched bugs    │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ CLOUD                 │ • Shared Responsibility: Customer ALWAYS owns Data   │
│                       │   & IAM across IaaS, PaaS, and SaaS                  │
│                       │ • CSPM fixes misconfigs; CASB governs Shadow SaaS    │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ SUPPLY CHAIN & CONFIG │ • SCA + SBOM catch vulnerable transitive libraries   │
│                       │ • Dependency Confusion & Hardware Interdiction       │
│                       │ • IaC + CIS Benchmarks kill Configuration Drift      │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ MOBILE & ZERO-DAY     │ • Side Loading skips store vetting; Jailbreak (iOS)  │
│                       │   & Root (Android) break app sandboxing ──► MDM      │
│                       │ • Zero-Day (no patch) ──► Behavioral EDR + Virtual   │
│                       │   Patching (WAF/IPS) + Coordinated Disclosure        │
└───────────────────────┴──────────────────────────────────────────────────────┘
```

---

## 🗃️ Today's Anki Flashcard Deck
- **File:** `Anki Decks/Daily Decks/Day06_Web_Application_Attacks_OWASP_Top_10.tsv`
- **Card Count:** 61 high-yield cards
- **Anki Tag Filter:** `tag:SY0-701::Day06`

### Sample Flashcards Preview:
1. *What is the #1 programmatic defense against SQL Injection (SQLi)?*
2. *What are the three types of Cross-Site Scripting (XSS)?*
3. *What IP address in web logs strongly indicates a cloud SSRF metadata theft attempt?*
4. *What is the difference between End-of-Life (EOL) and End-of-Service-Life (EOSL)?*
5. *What is Resource Reuse in virtualization?*
6. *What is the difference between Jailbreaking and Rooting?*

---

## 🧠 End-of-Day Knowledge Challenge
Before moving to Day 07, test your mastery on these exam-style scenarios:
1. *A web log shows `GET /download?file=../../../../etc/shadow` followed by another request containing `http://169.254.169.254/latest/meta-data/`. Name both attacks and their primary mitigations.*
2. *A forum user posts a malicious `<script>` tag in a product review that steals session cookies from every customer who views that page. Which XSS variant is this, and which two defenses stop both the script execution and the cookie theft?*
3. *An attacker inside a low-privilege cloud VM exploits a virtual NIC driver bug to gain control of the underlying ESXi host and read memory from neighboring customer VMs. What attack occurred?*
4. *A company uses a SaaS CRM platform and accidentally leaves customer export reports publicly downloadable. Under the Shared Responsibility Model, who is accountable—the SaaS provider or the customer—and what tool class detects cloud misconfigurations continuously?*
5. *An employee downloads a free `.apk` utility from a third-party blog on their rooted BYOD Android phone, bypassing Google Play. Which two mobile vulnerabilities are present, and how should MDM respond?*
6. *An ethical researcher discovers an unpatched remote code execution bug in a VPN appliance and gives the vendor 90 days privately to release a fix before publishing a CVE. What disclosure model is this?*
