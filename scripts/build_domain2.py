import os

def get_domain2_notes():
    notes = {}
    
    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.0 - Domain 2 Overview.md"] = """# Domain 2: Threats, Vulnerabilities, and Mitigations (22% of Examination)

## Overview
Domain 2 represents the second largest domain on the CompTIA Security+ SY0-701 exam, accounting for **22% of the test** (approximately 19 to 20 questions).

This domain evaluates your ability to analyze threat actors, identify diverse threat vectors and attack surfaces, understand vulnerability classifications (from application bugs to supply chain risks), recognize indicators of malicious activity across systems and networks, and apply appropriate mitigation techniques.

---

## Exam Objectives in Domain 2
- [[2.1 - Threat Actors & Motivations|2.1 Compare and contrast common threat actors and motivations]]
- [[2.2 - Threat Vectors & Attack Surfaces|2.2 Explain common threat vectors and attack surfaces]]
- [[2.3 - Vulnerability Types & Exposures|2.3 Explain various types of vulnerabilities]]
- [[2.4 - Indicators of Malicious Activity (Malware, Social Eng, Network Attacks)|2.4 Given a scenario, analyze indicators of malicious activity]]
- [[2.5 - Enterprise Mitigation Techniques|2.5 Explain the purpose of mitigation techniques used to secure the enterprise]]

---

## High-Yield Concepts & Exam Traps
1. **Threat Actor Nuance:** Understand the difference between an **APT** (stealthy, highly funded, nation-state, long dwell time) and **Organized Crime** (financially motivated, ransomware) versus **Hacktivists** (political or ideological motive).
2. **Social Engineering Principles:** Memorize Robert Cialdini's psychological triggers: *Authority, Urgency, Scarcity, Consensus/Social Proof, Familiarity/Liking, Trust*.
3. **Application Attacks:** 
   - SQL Injection (`' OR '1'='1`) is mitigated via **Parameterized Queries (Prepared Statements)**.
   - Cross-Site Scripting (XSS) executes malicious scripts in the victim's browser and is mitigated via **Input Validation** and **Output Encoding**.
   - Cross-Site Request Forgery (CSRF) tricks an authenticated browser into unauthorized state-changing actions, mitigated via **Anti-CSRF Tokens** and SameSite cookies.
   - Server-Side Request Forgery (SSRF) tricks a backend server into making requests to internal private assets.
4. **Network & Wireless Attacks:** Differentiate **ARP Poisoning** (Layer 2 MitM on local LAN) from **DNS Poisoning** (redirecting domain lookups) and **Evil Twin** (malicious rogue Wi-Fi AP cloning the legitimate SSID).
5. **Password Attacks:** Differentiate **Credential Stuffing** (testing massive lists of leaked username/password pairs across many services) from **Password Spraying** (testing a few common passwords against many user accounts to bypass account lockouts).

---
## Related Flashcard Decks
- [[Anki Decks/Domain_2_Threats_Vulnerabilities_and_Mitigations.tsv|Domain 2 Anki Flashcard TSV]]
- [[Anki Decks/CompTIA_Security_Plus_SY0-701_Master_Deck.tsv|Full SY0-701 Master Deck]]
"""

    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.1 - Threat Actors & Motivations.md"] = """# 2.1 Threat Actors & Motivations

## Threat Actor Profiles

| Threat Actor | Origin | Sophistication | Funding / Resources | Primary Motivation | Typical Targets & Tactics |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Nation-State / APT (Advanced Persistent Threat)** | External | Extremely High | Massive (Government funded) | Geopolitical, cyber espionage, strategic disruption, war. | Critical infrastructure, defense contractors, government agencies. Uses zero-days, custom malware, long-term stealth. |
| **Organized Crime** | External | High | Significant (Self-funded through cybercrime) | Direct financial gain. | Ransomware, banking Trojans, BEC, data extortion, credential selling on dark web marketplaces. |
| **Insider Threat** | Internal | Varies (Low to High) | Low (Uses existing internal access) | Revenge, grievance, financial gain, accidental/negligence. | Sensitive internal databases, source code, trade secrets. Bypasses perimeter controls by leveraging authorized credentials. |
| **Hacktivist** | External | Medium | Low to Moderate | Political, social, or environmental ideology. | Website defacement, Distributed Denial of Service (DDoS), leaking embarrassing internal emails. |
| **Unskilled Attacker (Script Kiddie)** | External | Low | Low (Open-source tools) | Notoriety, curiosity, thrills, chaos. | Publicly available exploit scripts, automated port scanners, off-the-shelf DDoS tools. |
| **Competitors** | External | Moderate to High | Moderate to High | Corporate espionage, commercial advantage, theft of IP. | Product roadmaps, customer lists, proprietary algorithms. |
| **Shadow IT** | Internal | Low to Moderate | Internal department funds | Convenience, productivity workarounds. | Unapproved cloud SaaS apps, unsanctioned network equipment, creating unmonitored blind spots. |

---

## Threat Actor Attributes
- **Internal vs. External:** Internal actors already possess authenticated access and physical or logical proximity; external actors must penetrate external perimeters.
- **Resources & Funding:** Determines how long an actor can sustain an attack campaign (e.g., nation-states maintain multi-year persistent footholds).
- **Level of Sophistication & Capability:** Ranges from using pre-packaged automated scripts to engineering novel hardware implants and multi-stage zero-day chains.

---

## Common Threat Actor Motivations
- **Data Exfiltration:** Silently copying proprietary blueprints, PII, or classified records out of the network.
- **Espionage:** Sustained intelligence gathering against nation-states or corporate competitors.
- **Service Disruption:** Taking down critical services via DDoS or destructive wiper malware.
- **Blackmail / Extortion:** Coercing victims via ransomware encryption or threatening public leaks of stolen data.
- **Financial Gain:** Direct theft via BEC wire fraud, credential sales, or financial malware.
- **Philosophical / Political Beliefs:** Ideological activism targeting government or corporate policies.
- **Revenge & Chaos:** Retaliation by disgruntled insiders or disruption for thrills.

---

## 🔗 Day 04 In-Depth Video Guide
- [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 020 - Threat Actors - APTs, Organized Crime, Insiders & Motivations|Video 020: Threat Actors & Motivations]]
"""

    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.2 - Threat Vectors & Attack Surfaces.md"] = """# 2.2 Threat Vectors & Attack Surfaces

## 1. Threat Vectors (Pathways of Attack)
A **threat vector** is the specific pathway or mechanism an adversary uses to gain unauthorized access or deliver a payload.

- **Message-Based (Email, SMS, IM):** The #1 primary attack vector globally (phishing, smishing, malicious macros, credential harvesting, collaboration chat lures).
- **Image-Based & File-Based:** Steganographic payloads, QR code phishing (Quishing), malicious PDFs, ISO containers, and trojanized installers.
- **Voice Calls (Vishing):** Phone/VoIP social engineering leveraging spoofed Caller ID or AI voice cloning.
- **Removable Devices:** USB flash drive drops (Baiting), rogue BadUSB / Rubber Ducky HID keystroke injection devices.
- **Vulnerable Software & Unsupported (EOL) Systems:** Unpatched CVEs or legacy systems past End-of-Life requiring compensating controls (VLAN isolation/air gap).
- **Unsecure Networks:** Open Wi-Fi, deprecated wireless encryption, unprotected lobby Ethernet jacks (mitigated via 802.1X NAC and VPNs).
- **Supply Chain (MSPs, Vendors, Suppliers):** Compromising an upstream software vendor (e.g., SolarWinds Orion backdoor), Managed Service Provider (MSP), or hardware supplier to breach downstream clients.
- **Human Vectors & Social Engineering:** Phishing, Spear Phishing, Whaling, BEC, Impersonation, Pretexting, Typosquatting, Watering Hole attacks, Baiting, Quid Pro Quo, and Disinformation.

---

## 2. Attack Surfaces
An **attack surface** is the total sum of all reachable entry points, interfaces, and vulnerabilities where an unauthorized user can try to enter or extract data.

```
                    ┌──────────────────────────────┐
                    │      Total Attack Surface    │
                    └──────────────┬───────────────┘
          ┌────────────────────────┼────────────────────────┐
          ▼                        ▼                        ▼
[ Network Surface ]       [ Software Surface ]      [ Human Surface ]
Open ports, VPNs,         APIs, web applications,   Employees susceptible
firewall rules, Wi-Fi     services, unpatched code  to social engineering
```

### Attack Surface Reduction (ASR) Strategies:
1. **Port & Service Hardening:** Close all non-essential open service ports; disable unused network protocols and daemons.
2. **Principle of Least Privilege (PoLP):** Restrict user and service account privileges to only what is strictly necessary.
3. **Application Allowlisting:** Permit only explicitly approved and cryptographically hashed software binaries to run.
4. **Network Segmentation:** Isolate sensitive databases, EOL systems, and management planes from public-facing or user subnets.
5. **Removing Default Credentials:** Force password changes immediately upon device deployment.

---

## 🔗 Day 04 In-Depth Video Guides
- [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 021 - Common Threat Vectors - Attack Surfaces, Supply Chain & Shadow IT|Video 021: Common Threat Vectors & Attack Surfaces]]
- [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 022 - Phishing - Spear Phishing, Whaling, Vishing, Smishing & BEC|Video 022: Phishing Variants & BEC]]
- [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 023 - Impersonation - Pretexting, Brand Spoofing & Typosquatting|Video 023: Impersonation, Pretexting & Typosquatting]]
- [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 024 - Watering Hole Attacks - Reconnaissance, Compromise & Drive-By Delivery|Video 024: Watering Hole Attacks]]
- [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 025 - Other Social Engineering - Cialdini Principles, Baiting & Misinformation|Video 025: Social Engineering Principles, Baiting & Disinformation]]
"""

    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.3 - Vulnerability Types & Exposures.md"] = """# 2.3 Vulnerability Types & Exposures

## 1. Memory, Concurrency & Software Vulnerabilities
- **Memory Injection (Process Injection):** Executing malicious code inside the live RAM address space of a legitimate running process.
  - *Variants:* **DLL Injection**, **Reflective DLL Injection** (fileless in RAM), **Process Hollowing** (spawning suspended, replacing code in RAM), and **DLL Side-Loading**.
  - *Related Memory Bugs:* **Use-After-Free (UAF)** (dangling pointer reuse), **Null Pointer Dereference**, and **Memory Leaks**.
- **Buffer Overflow:** Writing more data into a fixed-length memory buffer than it can hold, overflowing adjacent memory registers to execute arbitrary code or crash the application.
  - *Variants:* **Stack-Based Overflow** (overwrites saved return address), **Heap-Based Overflow** (corrupts heap metadata/pointers), **Integer Overflow** (numeric wraparound bypassing size checks), and **Buffer Over-Read** (e.g., Heartbleed leaking adjacent RAM).
  - *Defenses:* **Bounds Checking**, **Memory-Safe Languages** (Rust, Go, Java, C#), **Stack Canaries**, **DEP / NX Bit** (non-executable stack/heap), and **ASLR** (randomized memory addresses).
- **Race Condition (TOCTOU - Time-of-Check to Time-of-Use):** Concurrency flaw where an attacker manipulates a shared resource in the microsecond gap between permission verification and resource access (e.g., Symlink swaps, double-spend API calls).
  - *Defenses:* **Atomic Operations**, **Mutexes/Semaphores (Locking)**, **File Descriptor Validation**, and **ACID Database Transactions**.
- **Malicious Updates:** Malware delivered via compromised legitimate vendor build/update channels (e.g., SolarWinds SUNBURST, NotPetya) or spoofed browser update lures.
  - *Defenses:* **Code Signing**, **SHA-256 Checksum Verification**, **TLS 1.3**, **Staged (Canary) Patch Rollouts**, **SBOMs**, and **EDR + Egress Filtering**.

---

## 2. Web Application Vulnerabilities (OWASP Top 10)

### A. SQL Injection (SQLi)
- **Concept:** Inserting malicious SQL query commands into user input fields to manipulate database queries.
- **Example:** `' OR '1'='1' --`
- **Mitigation:** **Parameterized Queries (Prepared Statements)** and Input Validation.

### B. Cross-Site Scripting (XSS)
- **Concept:** Injecting malicious client-side JavaScript into web applications to execute in unsuspecting users' browsers (stealing session cookies or redirecting).
- **Types:**
  - **Stored (Persistent) XSS:** Malicious script is saved in the database (e.g., comment board) and served to every visitor.
  - **Reflected XSS:** Script is reflected off a web server in an immediate HTTP response (e.g., malicious URL query string).
  - **DOM-based XSS:** Vulnerability resides entirely in client-side JavaScript executing in the browser's Document Object Model.
- **Mitigation:** Context-sensitive **Output Encoding** and strict **Input Sanitization**, Content Security Policy (CSP).

### C. Cross-Site Request Forgery (CSRF / XSRF)
- **Concept:** Tricking an authenticated user's browser into submitting unauthorized HTTP requests to a vulnerable application where the user is already logged in.
- **Mitigation:** Unique cryptographically random **Anti-CSRF Tokens** per session/request, SameSite cookie attributes.

### D. Server-Side Request Forgery (SSRF)
- **Concept:** Tricking a backend server into making HTTP/network requests to internal or external systems that the attacker cannot reach directly (e.g., fetching AWS EC2 metadata from `http://169.254.169.254`).
- **Mitigation:** URL Allowlisting, blocking private/link-local IP ranges, enforcing **AWS IMDSv2**.

### E. Directory Traversal & XXE Injection
- **Directory (Path) Traversal:** Escaping the web root via dot-dot-slash patterns (`../../../../etc/passwd`) to read arbitrary OS files.
- **XML External Entity (XXE):** Abusing misconfigured XML parsers to disclose local files or trigger SSRF.

---

## 3. Operating System, Hardware, Virtualization, Cloud, Supply Chain, Mobile & Zero-Day
- **Kernel & Driver Flaws (Ring 0):** Privilege escalation inside core OS kernels or **BYOVD (Bring Your Own Vulnerable Driver)** attacks disabling EDR from Ring 0. Mitigated via **Driver Signature Enforcement (DSE)** and HVCI.
- **Hardware & Firmware:** UEFI/BIOS bootkits persist across disk wipes (mitigated via **UEFI Secure Boot + TPM**); CPU side channels (**Spectre/Meltdown**) and DRAM **Rowhammer**; **EOL** (sales end) vs. **EOSL** (all patches/support end).
- **Virtualization:** **VM Escape** (breaking out to the hypervisor), **Resource Reuse** (unzeroed RAM/storage leaking across VMs), **VM Sprawl**, Snapshot patch rollbacks, and **Container Escape** (shared host kernel).
- **Cloud-Specific:** **Shared Responsibility Model** (Customer always secures Data, Accounts & IAM across IaaS/PaaS/SaaS); public storage buckets, insecure APIs, exposed IAM keys. Mitigated via **CSPM** (misconfigs) and **CASB** (Shadow SaaS/DLP).
- **Supply Chain & Misconfigurations:** Service providers (MSPs), software dependencies (**SCA**, **SBOM**, Dependency Confusion), **Hardware Interdiction**, default credentials, open ports, verbose errors, Open Redirects, and Configuration Drift (mitigated via **IaC** and **CIS Benchmarks/STIGs**).
- **Mobile Devices:** **Side Loading** (bypassing official stores), **Jailbreaking (iOS)** and **Rooting (Android)** (breaking app sandboxing). Mitigated via **MDM/UEM**, Root/Jailbreak detection, and **BYOD Containerization** with Selective Wipe.
- **Zero-Day Vulnerability vs. Exploit:** Undiscovered flaw with zero official patch vs. weaponized exploit code. Mitigated via **Behavioral EDR**, **Virtual Patching (IPS/WAF)**, microsegmentation, **Coordinated Disclosure**, **Bug Bounties**, and **CISA KEV** feeds.

---

## 🔗 Day 05 & Day 06 In-Depth Video Guides
- [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 026 - Memory Injections - DLL Injection, Process Hollowing & Defenses|Video 026: Memory Injections & Process Hollowing]]
- [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 027 - Buffer Overflows - Stack, Heap, Integer Overflows & ASLR-DEP|Video 027: Buffer Overflows, ASLR & DEP]]
- [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 028 - Race Conditions - TOCTOU, TOC-TOU Exploits & Locking Defenses|Video 028: Race Conditions & TOCTOU]]
- [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 029 - Malicious Updates - Supply Chain Poisoning, Code Signing & Verification|Video 029: Malicious Updates & Code Signing]]
- [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 030 - Operating System Vulnerabilities - Kernel Flaws, Zero-Days & Patch Management|Video 030: OS Vulnerabilities, Kernel Flaws & Zero-Days]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 031 - SQL Injection - Syntax, Union-Blind SQLi & Parameterized Queries|Video 031: SQL Injection & Parameterized Queries]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 032 - Cross-Site Scripting - Stored, Reflected, DOM XSS, CSRF & SSRF|Video 032: XSS, CSRF & SSRF]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 033 - Hardware Vulnerabilities - Firmware, EOL-EOSL & Legacy Systems|Video 033: Hardware, Firmware & EOL/EOSL]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 034 - Virtualization Vulnerabilities - VM Escape, Resource Reuse & Hypervisors|Video 034: Virtualization, VM Escape & Resource Reuse]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 035 - Cloud-Specific Vulnerabilities - Shared Responsibility, APIs & Misconfigured Storage|Video 035: Cloud Vulnerabilities, CSPM & CASB]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 036 - Supply Chain Vulnerabilities - Service Providers, Hardware & Dependencies|Video 036: Supply Chain, SCA & SBOM]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 037 - Misconfiguration Vulnerabilities - Default Creds, Open Permissions & Unsecured Services|Video 037: Misconfigurations & Hardening Baselines]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 038 - Mobile Device Vulnerabilities - Sideloading, Jailbreaking & Rooting|Video 038: Mobile Security, Sideloading & MDM]]
- [[00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 039 - Zero-Day Vulnerabilities - Discovery, Exploit Markets & Compensating Defenses|Video 039: Zero-Day Disclosure & Defenses]]
"""

    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.4 - Indicators of Malicious Activity (Malware, Social Eng, Network Attacks).md"] = """# 2.4 Indicators of Malicious Activity

## 1. Malware Classifications

| Malware Type | Defining Behavior | Key Indicator / Signature |
| :--- | :--- | :--- |
| **Ransomware** | Encrypts victim files using strong asymmetric/symmetric ciphers; demands cryptocurrency payment for decryption key. | Sudden spike in high disk I/O, modified file extensions (`.locked`), ransom note on desktop. |
| **Trojan** | Masquerades as legitimate, useful software while concealing a hidden malicious payload. | Unrecognized outbound network connections to unknown IP addresses; installation of backdoors. |
| **Worm** | Self-replicating malware that spreads across networks **without user intervention** by exploiting vulnerabilities. | Massive network traffic spikes, port scans originating from internal hosts. |
| **Rootkit** | Operates at kernel/ring 0 or hypervisor level; conceals processes, files, and registry keys from the OS. | OS utility discrepancies (Task Manager shows low CPU while machine fans spin violently); requires clean OS reinstall. |
| **Spyware / Keylogger** | Silently tracks keystrokes, screen captures, audio, and personal data. | Sluggish keyboard responsiveness, unexpected background network transfers. |
| **Botnet / C2** | Compromised devices (bots/zombies) controlled remotely by a Botmaster via Command and Control (C2) channels. | Periodic beaconing traffic, IRC/HTTPS traffic to dynamic DNS endpoints. |
| **Logic Bomb** | Dormant code triggered by a specific event, condition, or date/time (e.g., employee termination date). | Sudden database deletion triggered by change in HR roster table. |
| **Fileless Malware** | Operates entirely in RAM and abuses native administrative tools (PowerShell, WMI, living-off-the-land binaries [LOLBins]). | No malicious executable files found on disk; suspicious PowerShell executions in RAM logs. |

---

## 2. Social Engineering Techniques
- **Phishing:** Broad, untargeted fraudulent emails attempting to deceive recipients into providing credentials or downloading malware.
- **Spear Phishing:** Highly customized phishing targeted at a specific individual or organization using gathered reconnaissance.
- **Whaling:** Spear phishing targeting high-profile corporate executives (CEOs, CFOs).
- **Vishing:** Voice phishing conducted over phone or VoIP calls.
- **Smishing:** Phishing conducted via SMS text messaging.
- **Business Email Compromise (BEC):** Attacker impersonates an executive or vendor to trick financial personnel into making fraudulent wire transfers.
- **Watering Hole Attack:** Attacker infects a specific third-party website frequently visited by employees of the target organization.
- **Pretexting:** Fabricating an elaborate scenario or persona to manipulate the target into disclosing sensitive information.
- **Baiting:** Leaving infected physical media (e.g., USB drive labeled "Executive Salaries Q4") in a public area for someone to plug in.

---

## 3. Network & Infrastructure Attacks
- **Distributed Denial of Service (DDoS):**
  - *SYN Flood:* Exploits TCP 3-way handshake by sending endless SYN packets without acknowledging SYN-ACKs, exhausting server connection queues.
  - *Amplification Attack:* Uses open UDP services (NTP, DNS, SNMP) with forged source IPs to generate huge response payloads directed at the victim.
- **Man-in-the-Middle (MitM) / On-Path Attack:**
  - *ARP Poisoning:* Sending spoofed ARP replies onto a local LAN to bind the attacker's MAC address with a legitimate default gateway's IP address.
  - *DNS Poisoning (Cache Poisoning):* Injecting false DNS records into a recursive resolver cache to redirect users to malicious servers.
- **Wireless Exploits:**
  - *Rogue Access Point:* An unauthorized wireless access point connected directly to a corporate network without admin knowledge.
  - *Evil Twin:* A rogue AP configured with the **identical SSID, MAC address, and visual portal** as the legitimate network to intercept user credentials.
  - *Deauthentication Attack:* Transmitting spoofed 802.11 management frames to kick clients off a legitimate wireless network.

---

## 4. Password & Credential Attacks
- **Brute Force:** Testing every possible character combination until the correct password is found.
- **Dictionary Attack:** Testing lists of pre-compiled words and commonly used passwords.
- **Password Spraying:** Testing a single common password (e.g., `Autumn2026!`) across hundreds of user accounts to evade account lockout thresholds.
- **Credential Stuffing:** Automated injection of stolen username/password pairs breached from one site against completely unrelated services.
- **Pass-the-Hash:** Stealing an NTLM password hash from memory and presenting it directly to authenticate over the network without ever needing the cleartext password.
"""

    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.5 - Enterprise Mitigation Techniques.md"] = """# 2.5 Enterprise Mitigation Techniques

## Core Mitigation Strategies

```
┌─────────────────────────────────────────────────────────────────┐
│               Enterprise Defense-in-Depth Layering              │
└────────────────────────────────┬────────────────────────────────┘
                                 │
     ┌───────────────────────────┼───────────────────────────┐
     ▼                           ▼                           ▼
[ Network Layer ]       [ Endpoint Layer ]          [ Application Layer ]
VLAN Segmentation,      Host Firewall, EDR,         Input Validation,
ACLs, Firewalls,        Patch Management,           Parameterized Queries,
Air Gaps, 802.1X        Application Allowlisting    Anti-CSRF Tokens, WAF
```

### 1. Segmentation & Isolation
- **VLANs (Virtual LANs):** Logically segmenting network broadcast domains.
- **Microsegmentation:** Enforcing strict East-West traffic filtering between workloads in virtualized/cloud datacenters.
- **Air Gapping:** Physical disconnection for critical ICS/SCADA systems.

### 2. Access Control Lists (ACLs) & Firewalls
- Filtering network traffic at Layer 3/4 (stateless/stateful) and Layer 7 (Application/NGFW).
- Enforcing explicit **Implicit Deny** (the final rule drops all unmatched traffic).

### 3. Application Hardening & Control
- **Application Allowlisting:** Modern standard over blocklisting; only explicitly approved hash-verified binaries are permitted to execute.
- **Input Validation & Sanitization:** Ensuring all incoming user input matches strict type, length, and format criteria before backend processing.
- **Parameterized Queries:** Completely separates SQL code from user-supplied data, neutralizing SQL Injection.

### 4. Patch & Configuration Management
- Standardizing system baselines against recognized security benchmarks (e.g., **CIS Benchmarks** or DoD STIGs).
- Implementing automated vulnerability scanning and rapid patch deployment cycles.
"""

    return notes


def get_domain2_flashcards():
    cards = [
        # 2.1 Threat Actors & Motivations (Day 04)
        (
            "What are the three core attributes used to classify threat actors in Security+?",
            "1. <b>Internal vs. External</b><br>2. <b>Resources & Funding</b><br>3. <b>Level of Sophistication & Capability</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What are the seven primary threat actor categories tested in CompTIA Security+ SY0-701?",
            "1. <b>Nation-State / APT</b><br>2. <b>Organized Crime</b><br>3. <b>Insider Threat</b><br>4. <b>Hacktivist</b><br>5. <b>Unskilled Attacker (Script Kiddie)</b><br>6. <b>Competitors</b><br>7. <b>Shadow IT</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is a Nation-State / Advanced Persistent Threat (APT) actor?",
            "A government-sponsored, heavily funded adversary focused on long-term stealth espionage or critical infrastructure disruption.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is the primary motivation of an Organized Crime cyber threat group?",
            "Direct <b>financial gain</b> through ransomware, extortion, banking fraud, and dark web data sales.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "Why do Insider Threats represent one of the most dangerous threat categories?",
            "They already possess authorized credentials and internal access, bypassing external perimeter defenses.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is the difference between a Malicious Insider and an Unintentional Insider?",
            "<b>Malicious</b> intentionally harms or steals data; <b>Unintentional</b> causes breaches through negligence or human error.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is a Hacktivist?",
            "A threat actor driven by political, social, or environmental ideology using defacement, DDoS, or leaks.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is an Unskilled Attacker (Script Kiddie)?",
            "A low-sophistication actor relying on pre-built public exploit tools for curiosity, thrills, or notoriety.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is the primary motivation of a Competitor threat actor?",
            "Corporate espionage and commercial advantage through theft of intellectual property, blueprints, or customer lists.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is Shadow IT, and what security risk does it introduce?",
            "Unapproved hardware, software, or cloud apps deployed without IT oversight, creating unmonitored attack surfaces.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What are six common threat actor motivations listed in SY0-701?",
            "1. <b>Data Exfiltration</b><br>2. <b>Espionage</b><br>3. <b>Service Disruption</b><br>4. <b>Blackmail / Extortion</b><br>5. <b>Financial Gain</b><br>6. <b>Philosophical / Political Beliefs</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is Data Exfiltration as a threat actor motivation?",
            "Unauthorized copying and transfer of sensitive intellectual property, PII, or classified files out of a network.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is Service Disruption as a threat actor motivation?",
            "Degrading or halting system availability through DDoS attacks, wipers, or infrastructure sabotage.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is Blackmail / Extortion as a threat actor motivation?",
            "Coercing victims into paying ransom by encrypting data or threatening public release of stolen files.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        # 2.2 Threat Vectors & Attack Surfaces (Day 04)
        (
            "What is the difference between a Threat Vector and an Attack Surface?",
            "<b>Threat Vector</b> is the specific attack pathway; <b>Attack Surface</b> is the total sum of all reachable entry points.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "What are six common enterprise threat vector categories in SY0-701?",
            "1. <b>Message-Based (Email, SMS, IM)</b><br>2. <b>Image & File-Based</b><br>3. <b>Voice Calls</b><br>4. <b>Removable Devices</b><br>5. <b>Vulnerable / Unsupported Systems</b><br>6. <b>Supply Chain</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "Which threat vector is the #1 primary initial access pathway in enterprise breaches?",
            "<b>Message-based vectors</b> (specifically phishing emails with malicious links or attachments).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "How does a BadUSB (Rubber Ducky) device exploit the removable media threat vector?",
            "Impersonates a trusted USB keyboard (HID) to automatically inject malicious keystrokes and commands.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "What is the security risk of Unsupported Systems (End-of-Life / EOL)?",
            "No longer receive vendor security patches, leaving newly discovered vulnerabilities permanently exploitable.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "How should an organization mitigate an End-of-Life (EOL) system that cannot be immediately replaced?",
            "Deploy <b>compensating controls</b> such as strict VLAN isolation, network segmentation, or air-gapping.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "What is the security risk of Open Service Ports and Default Credentials?",
            "Unnecessary listening ports widen the network attack surface, while unchanged factory logins allow instant automated compromise.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "What is a Supply Chain Attack?",
            "Compromising an upstream vendor, supplier, or software update pipeline to breach trusted downstream client networks.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 SupplyChain"
        ),
        (
            "What are the three primary Supply Chain threat vector targets in SY0-701?",
            "1. <b>Managed Service Providers (MSPs)</b><br>2. <b>Software Vendors</b><br>3. <b>Hardware Suppliers</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 SupplyChain"
        ),
        (
            "Why are Managed Service Providers (MSPs) high-value targets in supply chain attacks?",
            "Compromising one MSP's remote management tools grants privileged access to all downstream client networks.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 SupplyChain"
        ),
        (
            "What is Attack Surface Reduction (ASR)?",
            "Minimizing reachable entry points by closing unused ports, disabling unneeded services, and enforcing least privilege.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        # 2.2 / 2.4 Social Engineering, Phishing, Impersonation & Watering Hole (Day 04)
        (
            "What are the six major Phishing attack variants tested in Security+?",
            "1. <b>Bulk Phishing</b><br>2. <b>Spear Phishing</b><br>3. <b>Whaling</b><br>4. <b>Vishing</b><br>5. <b>Smishing</b><br>6. <b>Business Email Compromise (BEC)</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Bulk (Standard) Phishing?",
            "Broad, untargeted fraudulent emails sent en masse to harvest credentials or deliver malware.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Spear Phishing?",
            "Highly customized phishing targeting a specific individual, department, or organization using researched intelligence.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Whaling?",
            "Targeted spear phishing specifically aimed at high-profile corporate executives (e.g., CEO, CFO, board members).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Vishing (Voice Phishing)?",
            "Social engineering over phone or VoIP calls using spoofed Caller ID or AI voice cloning to extract credentials.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Smishing (SMS Phishing)?",
            "Fraudulent SMS text messages containing malicious links or urgent lures targeting mobile device users.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Quishing (QR Code Phishing)?",
            "Embedding malicious URLs inside QR code images to bypass email link scanners and redirect mobile devices.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Business Email Compromise (BEC)?",
            "Impersonating an executive or trusted vendor via email to trick finance staff into fraudulent wire transfers.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is the most effective procedural defense against Business Email Compromise (BEC) wire fraud?",
            "<b>Out-of-band verification</b> via a known trusted phone number combined with dual-approval controls.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "Why does FIDO2 / WebAuthn MFA defend effectively against real-time phishing proxies?",
            "Cryptographically binds authentication to the legitimate origin domain, refusing to sign in on spoofed sites.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Impersonation in social engineering?",
            "Assuming the identity of a trusted person, authority figure, or brand to manipulate victims into compliance.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Pretexting?",
            "Fabricating a believable scenario or backstory to engage a victim and extract sensitive data or access.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Brand Impersonation?",
            "Cloning trusted corporate brands, login portals, or support channels to lower victim skepticism and steal credentials.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Typosquatting (URL Hijacking)?",
            "Registering common misspellings of legitimate domains (e.g., exampel.com) to capture mistyped traffic.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is a Homograph (IDN) Attack?",
            "Using visually identical non-Latin Unicode characters in a domain name to spoof a legitimate brand URL.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Subdomain Spoofing in a phishing URL?",
            "Placing a trusted brand name as a subdomain of an attacker-controlled root domain (e.g., bank.com.evil.xyz).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is the difference between Tailgating and Piggybacking?",
            "<b>Tailgating</b> follows an authorized person without consent; <b>Piggybacking</b> enters with the authorized person's tricked consent.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is a Watering Hole Attack?",
            "Compromising a legitimate third-party website routinely visited by a target group to infect visitors.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "Why do attackers filter visitor IP addresses in a sophisticated Watering Hole attack?",
            "Delivers exploits exclusively to the target organization's IP range, preserving stealth and protecting zero-days.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "How does a Watering Hole attack bypass enterprise email security gateways?",
            "Infects victims during routine outbound web browsing to a trusted third-party site with zero inbound emails.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What are the primary endpoint defenses against a Watering Hole drive-by download?",
            "Prompt browser/OS patching, Least Privilege (no local admin), EDR monitoring, and Remote Browser Isolation.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What are the six psychological principles of influence exploited in social engineering?",
            "1. <b>Authority</b><br>2. <b>Intimidation</b><br>3. <b>Consensus / Social Proof</b><br>4. <b>Scarcity</b><br>5. <b>Familiarity / Liking</b><br>6. <b>Trust & Urgency</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "In social engineering, how does an attacker exploit Authority?",
            "Invokes executive titles, uniforms, or official rank to trigger automatic human obedience.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "In social engineering, how does an attacker exploit Intimidation?",
            "Uses threats of firing, legal consequences, or aggressive anger to bully victims into bypassing controls.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "In social engineering, how does an attacker exploit Consensus (Social Proof)?",
            "Claims peers or other departments already complied to leverage herd mentality and lower skepticism.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "In social engineering, how does an attacker exploit Scarcity?",
            "Creates fear of missing out (FOMO) by claiming an offer, prize, or resource is strictly limited.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "In social engineering, how does an attacker exploit Familiarity (Liking)?",
            "Builds rapport, flattery, or shared personal interests so victims lower defenses out of goodwill.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "In social engineering, how does an attacker exploit Urgency?",
            "Imposes artificial tight deadlines to induce panic and stop victims from pausing to verify requests.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Baiting in social engineering?",
            "Using a physical or digital lure (e.g., infected USB labeled 'Salaries') to exploit curiosity or greed.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Quid Pro Quo in social engineering?",
            "Promising a fake service, IT fix, or reward in exchange for sensitive credentials or security bypasses.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is a Hoax in social engineering?",
            "A fabricated warning or chain story circulated to cause panic, waste IT time, or trick users into deleting files.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is the difference between Misinformation and Disinformation?",
            "<b>Misinformation</b> is false information shared unintentionally; <b>Disinformation</b> is deliberately fabricated to deceive.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is an Influence Campaign?",
            "Coordinated disinformation operations using fake accounts or deepfakes to sway public opinion or damage reputations.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Shoulder Surfing, and what is its primary physical defense?",
            "Observing a victim's screen or keyboard directly; mitigated by polarized <b>privacy screens (filters)</b>.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is Dumpster Diving, and what is its primary defense?",
            "Searching physical trash for sensitive documents or credentials; mitigated by <b>cross-cut shredding</b> and Clean Desk Policies.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is an Invoice Scam?",
            "Submitting fraudulent or altered vendor bills hoping finance teams pay them without three-way verification.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        # 2.3 Memory, Software, Malicious Updates & OS Vulnerabilities (Day 05)
        (
            "What are the four primary memory injection techniques tested in cybersecurity?",
            "1. <b>DLL Injection</b><br>2. <b>Reflective DLL Injection</b><br>3. <b>Process Hollowing</b><br>4. <b>DLL Side-Loading / Hijacking</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Memory Injection (Process Injection)?",
            "Inserting and executing malicious code inside the live RAM address space of a legitimate running process.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "Why do attackers use Memory Injection instead of launching a standalone malware executable?",
            "Evades signature antivirus and allowlists while inheriting the host process's identity and privileges.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is DLL Injection?",
            "Forcing a legitimate running Windows process to load a malicious Dynamic Link Library from disk.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Reflective DLL Injection?",
            "Mapping a malicious DLL directly from memory without touching disk or calling standard OS loaders.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Process Hollowing?",
            "Spawning a legitimate process suspended, carving out its original RAM code, swapping in malware, and resuming it.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is DLL Side-Loading (DLL Hijacking)?",
            "Placing a malicious DLL earlier in the Windows search order so a signed application automatically loads it.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Use-After-Free (UAF) memory vulnerability?",
            "Continuing to reference a dangling pointer after its heap memory block was freed, enabling code execution.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Null Pointer Dereference vulnerability?",
            "Attempting to read or write through a NULL memory pointer, typically causing an application crash (DoS).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Memory Leak vulnerability?",
            "Repeatedly allocating RAM without releasing it, gradually exhausting system memory and causing crashes.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "Which security control is most effective at detecting fileless memory injection in RAM?",
            "<b>Endpoint Detection and Response (EDR)</b> monitoring sensitive memory APIs and unbacked executable RAM.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What are the four primary buffer and numeric overflow categories in application security?",
            "1. <b>Stack-Based Buffer Overflow</b><br>2. <b>Heap-Based Buffer Overflow</b><br>3. <b>Integer Overflow</b><br>4. <b>Buffer Over-Read</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Buffer Overflow vulnerability?",
            "Writing more data into a fixed-size memory buffer than allocated, spilling into adjacent memory to crash or execute code.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Stack-Based Buffer Overflow?",
            "Overflowing a stack buffer to overwrite the saved return address and redirect CPU execution to attacker shellcode.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Heap-Based Buffer Overflow?",
            "Overflowing dynamically allocated heap memory to corrupt adjacent object data or function pointers.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is an Integer Overflow (Wraparound) vulnerability?",
            "An arithmetic result exceeds a variable's bit limit and wraps around to zero or negative, bypassing size checks.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Buffer Over-Read vulnerability (e.g., Heartbleed)?",
            "Reading past the boundary of an allocated buffer, leaking sensitive adjacent RAM data like keys or passwords.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What are the five primary defenses against Buffer Overflow exploits?",
            "1. <b>Bounds Checking & Safe Functions</b><br>2. <b>Memory-Safe Languages</b><br>3. <b>Stack Canaries</b><br>4. <b>DEP / NX Bit</b><br>5. <b>ASLR</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Data Execution Prevention (DEP / NX Bit)?",
            "Marks stack and heap memory pages as non-executable so the CPU refuses to run injected shellcode.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Address Space Layout Randomization (ASLR)?",
            "Randomizes memory addresses of stack, heap, and libraries on launch so hardcoded exploit jumps fail.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Stack Canary (Stack Guard)?",
            "A secret random guard value before the saved return address that detects stack corruption and aborts execution.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "Why do Memory-Safe Languages (e.g., Rust, Go, Java, C#) prevent most buffer overflows?",
            "Automatically enforce strict memory bounds checking and safe memory management at compile or runtime.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is the primary developer-level code fix for buffer overflows in C/C++?",
            "Enforce strict input bounds checking and replace unsafe functions like strcpy() with bounded strncpy().",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Race Condition vulnerability?",
            "A concurrency flaw where security depends on the uncontrolled timing or sequence of simultaneous threads or processes.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Time-of-Check to Time-of-Use (TOCTOU) vulnerability?",
            "Exploiting the brief timing window between verifying a resource's permissions and actually using that resource.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "How does a Symlink Attack exploit a TOCTOU race condition?",
            "Swaps a verified temporary file for a symbolic link pointing to a sensitive system file right before a privileged write.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What are the four primary programming defenses against Race Conditions and TOCTOU?",
            "1. <b>Atomic Operations</b><br>2. <b>Mutexes & Semaphores (Locking)</b><br>3. <b>File Descriptor Checks</b><br>4. <b>ACID Database Transactions</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is an Atomic Operation in secure software design?",
            "An indivisible operation combining check and use into one uninterruptible step, eliminating the TOCTOU window.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "How do Mutexes and Semaphores prevent race conditions?",
            "Enforce mutual exclusion locks so only one thread can access or modify a shared resource at a time.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "Why should privileged programs validate open File Descriptors rather than filename paths?",
            "A file descriptor binds directly to the opened file object, preventing attackers from swapping paths via symlinks.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Malicious Update vulnerability?",
            "Malware delivered via a compromised legitimate vendor update channel or disguised as a spoofed update prompt.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What are the two primary ways attackers deliver Malicious Updates?",
            "1. <b>Compromised Legitimate Vendor Channel (Supply Chain)</b><br>2. <b>Fake / Spoofed Update Lures</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "Why are compromised legitimate software updates especially dangerous in enterprise networks?",
            "Update agents run with elevated SYSTEM/root privileges and often carry the vendor's genuine digital signature.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "How did the SolarWinds SUNBURST malicious update bypass basic code-signing checks?",
            "Attackers compromised the vendor's internal build server so the trojanized update received a genuine vendor signature.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "How do Code Signing and SHA-256 hash verification defend against tampered updates?",
            "Cryptographically confirm publisher authenticity and verify the downloaded binary was not altered in transit.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What transport flaw allows an on-path attacker to inject malware into legitimate software updates?",
            "Downloading update binaries over unencrypted HTTP without TLS authentication or signature checks.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "How do Staged (Canary) Patch Rollouts reduce the impact of a malicious or faulty update?",
            "Deploy updates first to a small monitored pilot ring before authorizing enterprise-wide production rollout.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Software Bill of Materials (SBOM)?",
            "A formal inventory listing every third-party library and open-source component embedded inside a software product.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What are the five major categories of Operating System vulnerabilities?",
            "1. <b>Kernel & Driver Flaws</b><br>2. <b>Built-In Network Service Flaws</b><br>3. <b>Zero-Day Vulnerabilities</b><br>4. <b>End-of-Life (EOL) Systems</b><br>5. <b>OS Misconfigurations</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is the difference between CPU Ring 0 and Ring 3?",
            "<b>Ring 0 (Kernel Mode)</b> has unrestricted hardware and RAM access; <b>Ring 3 (User Mode)</b> runs restricted applications.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Bring Your Own Vulnerable Driver (BYOVD) attack?",
            "Loading a legitimately signed but flawed kernel driver to escalate to Ring 0 and disable EDR controls.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Zero-Day Vulnerability?",
            "A newly discovered flaw unknown to the vendor with zero advance notice and no official patch available.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is the difference between a Zero-Day and an N-Day vulnerability?",
            "<b>Zero-Day</b> has no vendor patch yet; <b>N-Day</b> is a known flaw with an available patch not yet applied.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is the Window of Exposure in vulnerability management?",
            "The timeframe between when a vulnerability or patch becomes publicly known and when the organization patches it.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What are four primary compensating defenses against an unpatched Zero-Day vulnerability?",
            "1. <b>Virtual Patching (IPS / WAF)</b><br>2. <b>EDR Behavioral Detection</b><br>3. <b>Network Segmentation</b><br>4. <b>Disabling the Vulnerable Service</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Virtual Patching?",
            "Deploying IPS or WAF rules to block exploit payloads in network traffic before an official vendor patch is applied.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is an End-of-Life (EOL) / End-of-Service-Life (EOSL) vulnerability?",
            "Hardware or software past vendor retirement that no longer receives security patches or updates.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What are CIS Benchmarks and DISA STIGs used for in OS security?",
            "Prescriptive configuration hardening checklists to disable unused services, tighten permissions, and secure OS baselines.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Driver Signature Enforcement (DSE)?",
            "An OS kernel control requiring all kernel-mode drivers to carry a valid trusted digital signature before loading.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is Local Privilege Escalation (LPE)?",
            "Exploiting a kernel, driver, or misconfiguration flaw to elevate from a standard user account to SYSTEM or root.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        # 2.3 Web Application Attacks (Day 06)
        (
            "What is SQL Injection (SQLi)?",
            "Injecting malicious SQL syntax into untrusted user input to alter backend database query logic.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is the #1 programmatic defense against SQL Injection (SQLi)?",
            "<b>Parameterized Queries (Prepared Statements)</b>, which bind user input strictly as data rather than executable SQL.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What are five common SQL Injection (SQLi) techniques?",
            "1. <b>Tautology / Auth Bypass</b><br>2. <b>Error-Based SQLi</b><br>3. <b>UNION-Based SQLi</b><br>4. <b>Blind SQLi (Boolean & Time-Based)</b><br>5. <b>Stacked Queries</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "In a SQL Injection payload like admin' OR '1'='1' --, what does -- do?",
            "Comments out the remainder of the original SQL query, skipping password verification.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is UNION-Based SQL Injection?",
            "Appends a UNION SELECT clause to merge rows from sensitive database tables directly into the HTTP response.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Blind SQL Injection (Boolean-Based and Time-Based)?",
            "Infers database contents bit-by-bit using true/false page changes or forced response delays when errors are hidden.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is a Directory Traversal (Path Traversal) attack, and what log indicator reveals it?",
            "Escapes the web root to read restricted OS files, indicated by dot-dot-slash patterns (<b>../../../../etc/passwd</b>).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is XML External Entity (XXE) injection?",
            "Exploits misconfigured XML parsers to reference external entities, disclosing local server files or triggering SSRF.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is OS Command Injection?",
            "Appends shell command separators (;, &&, |) to user input to execute arbitrary operating system commands.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What Layer 7 appliance provides compensating protection against SQLi and XSS payloads?",
            "A <b>Web Application Firewall (WAF)</b> inspecting and blocking malicious HTTP requests.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "How does Database Least Privilege reduce the impact of a SQL Injection breach?",
            "Restricts the web app's DB account to required tables only, blocking DROP commands and OS shell execution.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Cross-Site Scripting (XSS)?",
            "Injecting malicious client-side JavaScript into a trusted web app so it executes inside victim browsers.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What are the three types of Cross-Site Scripting (XSS)?",
            "1. <b>Stored (Persistent) XSS</b><br>2. <b>Reflected (Non-Persistent) XSS</b><br>3. <b>DOM-Based XSS</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Stored (Persistent) XSS?",
            "Malicious script saved permanently in the server database that automatically executes for every user viewing the page.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Reflected (Non-Persistent) XSS?",
            "Malicious script embedded in a crafted URL or form that bounces back immediately in a single HTTP response.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is DOM-Based XSS?",
            "Client-side JavaScript vulnerability executing entirely in the browser's Document Object Model without touching the server.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What are the primary defenses against Cross-Site Scripting (XSS)?",
            "Context-sensitive <b>Output Encoding</b>, strict input sanitization, and a <b>Content Security Policy (CSP)</b>.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is the security purpose of the HttpOnly cookie flag?",
            "Prevents client-side JavaScript (document.cookie) from reading session cookies during an XSS attack.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Cross-Site Request Forgery (CSRF / XSRF)?",
            "Tricks an authenticated victim's browser into sending unauthorized state-changing HTTP requests using active session cookies.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What are the primary defenses against Cross-Site Request Forgery (CSRF)?",
            "Unique unpredictable <b>Anti-CSRF Tokens</b> per session/form combined with <b>SameSite</b> cookie attributes.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Server-Side Request Forgery (SSRF)?",
            "Manipulates a backend web server into making unauthorized requests to internal private networks or cloud metadata endpoints.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What IP address in web logs strongly indicates a cloud SSRF metadata theft attempt?",
            "<b>169.254.169.254</b> (cloud instance metadata service endpoint, mitigated via IMDSv2 and egress allowlisting).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        # 2.3 Hardware, Virtualization, Cloud, Supply Chain, Misconfiguration, Mobile & Zero-Day (Day 06)
        (
            "What are the three major hardware vulnerability categories in SY0-701?",
            "1. <b>Firmware Vulnerabilities</b><br>2. <b>End-of-Life (EOL) / End-of-Service-Life (EOSL)</b><br>3. <b>Legacy Systems</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "Why can a UEFI / BIOS firmware rootkit survive a full hard drive wipe and OS reinstall?",
            "It resides in non-volatile motherboard flash memory outside the hard drive and reloads before the OS starts.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What hardware security control cryptographically verifies boot firmware and OS loaders before startup?",
            "<b>UEFI Secure Boot</b> (anchored with Trusted Platform Module [TPM] measurements).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is the difference between End-of-Life (EOL) and End-of-Service-Life (EOSL)?",
            "<b>EOL</b> means the vendor stops selling the product; <b>EOSL</b> means all security patches and support permanently end.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is a Speculative Execution CPU vulnerability (e.g., Spectre / Meltdown)?",
            "Exploits CPU branch-prediction optimizations to leak protected kernel or cross-process RAM via side channels.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is a Rowhammer hardware attack?",
            "Repeatedly accesses adjacent DRAM rows to induce electrical leakage and flip protected memory bits.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What are the four major virtualization security risks tested in SY0-701?",
            "1. <b>VM Escape</b><br>2. <b>Resource Reuse</b><br>3. <b>VM Sprawl</b><br>4. <b>Snapshot Patch Rollback</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Virtual Machine (VM) Escape?",
            "Breaking out of an isolated guest VM to compromise the underlying hypervisor and co-resident VMs.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Resource Reuse in virtualization?",
            "Exposing leftover sensitive data in deallocated RAM or disk blocks reassigned to another VM without zeroing.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is VM Sprawl?",
            "Rapid, unmanaged creation of virtual machines that escape corporate asset tracking, patching, and monitoring.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What security risk occurs when restoring a Virtual Machine to an older Snapshot?",
            "Reverts the guest OS to an unpatched state, re-introducing previously fixed critical vulnerabilities.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "How does a Container Escape differ architecturally from a VM Escape?",
            "Containers share the single host OS kernel, allowing privileged container flaws to break directly into the host OS.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "Under the Cloud Shared Responsibility Model, what is the customer ALWAYS responsible for across IaaS, PaaS, and SaaS?",
            "Customer <b>data</b>, <b>user accounts</b>, and <b>Identity and Access Management (IAM)</b> permissions.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is the #1 leading cause of real-world cloud data breaches?",
            "<b>Customer misconfigurations</b> (such as public cloud storage buckets or overly permissive IAM/security groups).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Cloud Security Posture Management (CSPM)?",
            "Continuously scans cloud accounts to automatically detect and remediate security misconfigurations like public S3 buckets.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is a Cloud Access Security Broker (CASB)?",
            "Monitors user access to SaaS apps to discover Shadow IT, enforce cloud DLP, and block risky sharing.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "Why are insecure APIs a top vulnerability in cloud environments?",
            "Cloud control planes, storage, and provisioning are managed entirely via APIs; weak auth grants full infrastructure takeover.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is AWS IMDSv2 used to mitigate?",
            "Requires session-oriented tokens to block SSRF attacks from stealing temporary IAM credentials from 169.254.169.254.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What are the three primary Supply Chain vulnerability categories in Objective 2.3?",
            "1. <b>Service Providers (MSPs / Cloud)</b><br>2. <b>Hardware Suppliers</b><br>3. <b>Software Suppliers & Open-Source Dependencies</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Dependency Confusion / Typosquatting in software supply chains?",
            "Publishing malicious packages to public registries (npm, PyPI) matching internal or misspelled library names so builds pull them.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Hardware Interdiction in supply chain security?",
            "Secretly intercepting hardware devices during shipping to implant malicious chips or tampered firmware before delivery.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "How does Software Composition Analysis (SCA) mitigate software supply chain vulnerabilities?",
            "Automatically scans third-party libraries and open-source dependencies for known CVEs during CI/CD builds.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "Why are Vendor Risk Assessments and Right-to-Audit clauses essential for supply chain defense?",
            "Verify that upstream MSPs and suppliers maintain strong security controls before granting them network or code trust.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What are five common enterprise Misconfiguration vulnerabilities in SY0-701?",
            "1. <b>Default Credentials</b><br>2. <b>Open Ports & Unused Services</b><br>3. <b>Over-Permissive Access Controls</b><br>4. <b>Unencrypted Communications</b><br>5. <b>Error Handling Information Disclosure</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is a Security Misconfiguration vulnerability?",
            "Leaving insecure defaults, unnecessary services, excessive permissions, or weak cipher settings active in production.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "Why do Verbose Error Messages represent a web/system misconfiguration vulnerability?",
            "Leak internal stack traces, file paths, database versions, and SQL syntax that aid attacker reconnaissance.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is an Open Redirect vulnerability?",
            "A web misconfiguration allowing attackers to abuse a trusted domain's redirect parameter to forward victims to phishing sites.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "How do Infrastructure as Code (IaC) and Security Baselines prevent misconfigurations?",
            "Enforce repeatable, version-controlled hardened templates that automatically detect and eliminate configuration drift.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What are four major Mobile Device vulnerabilities tested in SY0-701?",
            "1. <b>Side Loading</b><br>2. <b>Jailbreaking (iOS)</b><br>3. <b>Rooting (Android)</b><br>4. <b>Unpatched / Outdated Mobile OS</b>",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Side Loading on a mobile device?",
            "Installing mobile applications from unofficial third-party sources, bypassing official app store security vetting.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is the difference between Jailbreaking and Rooting?",
            "<b>Jailbreaking</b> removes Apple iOS restrictions to run unauthorized apps; <b>Rooting</b> grants superuser (root) OS privileges on Android.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "Why do Jailbreaking and Rooting dramatically increase mobile security risk?",
            "Disable built-in OS sandboxing and code-signing protections, letting malware access other apps' data and system files.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "How does Mobile Device Management (MDM) mitigate mobile vulnerabilities?",
            "Enforces OS patching, blocks side loading, detects jailbroken/rooted devices, enforces encryption, and enables remote wipe.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Containerization (App Partitioning) on BYOD mobile devices?",
            "Isolates encrypted corporate email and apps in a managed workspace separate from personal apps, enabling selective remote wipe.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is the difference between a Zero-Day Vulnerability and a Zero-Day Exploit?",
            "A <b>Vulnerability</b> is the unpatched flaw itself; an <b>Exploit</b> is the working code weaponizing that flaw.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is Coordinated (Responsible) Vulnerability Disclosure?",
            "Privately reporting a discovered zero-day to the vendor with a grace period to build a patch before public release.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "What is a Bug Bounty Program?",
            "A crowdsourced initiative paying ethical security researchers rewards for responsibly reporting valid software vulnerabilities.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "Why are Zero-Day Exploits primarily used by Nation-State / APT actors rather than Script Kiddies?",
            "Discovering or purchasing weaponized zero-days costs hundreds of thousands to millions of dollars and requires deep skill.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        (
            "How do Threat Intelligence Feeds (e.g., CISA KEV, ISACs) help defend against newly emerging zero-days?",
            "Provide early Indicators of Compromise (IoCs) and vendor workarounds so SOC teams can deploy IPS/EDR blocks immediately.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 PlatformVulns"
        ),
        # 2.4 Indicators of Malicious Activity
        (
            "What is Fileless Malware and why is it difficult for traditional antivirus to detect?",
            "Malware that operates entirely in volatile system memory (RAM) and abuses native administrative tools (PowerShell, WMI, LOLBins) without dropping persistent binary executable files onto the physical hard drive.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 Malware"
        ),
        (
            "What is a Rootkit?",
            "A stealthy malicious software package designed to operate at the kernel or hypervisor level (Ring 0), actively intercepting OS APIs to hide its files, network connections, and processes from detection.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 Malware"
        ),
        (
            "How does ARP Poisoning facilitate a Man-in-the-Middle (On-Path) attack on a local LAN?",
            "The attacker sends unsolicited, spoofed ARP replies claiming that the default gateway's IP address is associated with the attacker's MAC address, routing all outbound local traffic through the attacker's machine.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 NetworkAttacks"
        ),
        (
            "What is an Evil Twin wireless attack?",
            "A rogue wireless access point configured with the <b>identical SSID and MAC address</b> as a legitimate network, broadcasting at higher power to trick nearby devices into connecting through it for eavesdropping.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 WirelessAttacks"
        ),
        (
            "What is the difference between Password Spraying and Credential Stuffing?",
            "<b>Password Spraying:</b> Trying one or two common passwords (e.g., `Winter2026!`) across hundreds of user accounts to avoid account lockout policies.<br><br><b>Credential Stuffing:</b> Automated testing of massive leaked username/password combos from prior breaches across completely different websites.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 PasswordAttacks"
        ),
        (
            "What is a Pass-the-Hash attack?",
            "An attack where the adversary steals a password hash directly from system memory (LSASS) and presents the raw hash directly to network services to authenticate via NTLM without ever having to crack the plaintext password.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 PasswordAttacks"
        ),
        # 2.5 Mitigation Techniques
        (
            "Why is Application Allowlisting superior to Application Blocklisting in high-security environments?",
            "Allowlisting adheres to default-deny: <b>only explicitly approved, cryptographically hashed applications can execute</b>, automatically blocking all unknown zero-day malware and unauthorized executables.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.5 Mitigations"
        ),
        # Domain 2 Extra High-Yield Cards
        (
            "What is the difference between Bluejacking and Bluesnarfing?",
            "<b>Bluejacking:</b> Sending unsolicited messages or business cards to nearby Bluetooth devices (annoyance, no data theft).<br><br><b>Bluesnarfing:</b> Unauthorized theft of data, contacts, messages, or photos from a Bluetooth-enabled device.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 WirelessAttacks"
        ),
        (
            "What is a Birthday Attack in cryptography and what does it exploit?",
            "A cryptographic attack that exploits the mathematics behind the birthday paradox to find two different input messages that produce the <b>same hash value (a collision)</b> in significantly fewer trials ($2^{n/2}$) than a brute-force search ($2^n$).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 CryptographicAttacks"
        ),
        (
            "What is Rainbow Table attack and how is it completely prevented?",
            "A precomputed lookup table of plaintext passwords and their corresponding cryptographic hashes used to reverse password hashes rapidly.<br><br><b>Prevention:</b> <b>Cryptographic Salting</b> and key stretching (e.g., bcrypt/Argon2), which render precomputed rainbow tables useless.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 PasswordAttacks"
        ),
        (
            "What is a Replay Attack and how do modern protocols defend against it?",
            "An attack where valid network data transmission is intercepted and maliciously repeated or delayed.<br><br><b>Defenses:</b> Cryptographic <b>Nonces</b> (numbers used once), <b>Timestamps</b> (e.g., Kerberos 5-minute threshold), and dynamic session tokens.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 NetworkAttacks"
        ),
        (
            "What is living-off-the-land (LOLBins) in cyber attacks?",
            "Adversaries utilizing legitimate, pre-installed operating system administration tools (e.g., `powershell.exe`, `certutil.exe`, `wmic.exe`, `bitsadmin.exe`) to execute attacks without downloading suspicious third-party malware binaries.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 Malware"
        ),
        (
            "What is Shimming vs Skimming in payment card attacks?",
            "<b>Skimming:</b> Physical device placed over a card reader to steal magnetic stripe data.<br><br><b>Shimming:</b> Extremely thin flexible circuit board inserted inside a card reader slot to intercept data directly from modern EMV chip cards.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 PhysicalAttacks"
        ),

    ]
    return cards

if __name__ == "__main__":
    print(f"Domain 2: {len(get_domain2_notes())} notes, {len(get_domain2_flashcards())} cards")
