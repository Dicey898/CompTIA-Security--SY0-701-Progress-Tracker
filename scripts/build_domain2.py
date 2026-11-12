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

| Threat Actor | Sophistication | Funding / Resources | Primary Motivation | Typical Targets & Tactics |
| :--- | :--- | :--- | :--- | :--- |
| **Nation-State / APT (Advanced Persistent Threat)** | Extremely High | Massive (Government funded) | Geopolitical, cyber espionage, strategic disruption, national advantage. | Critical infrastructure, defense contractors, government agencies. Uses zero-days, custom malware, long-term stealth. |
| **Organized Crime** | High | Significant (Self-funded through cybercrime) | Direct financial gain. | Ransomware, banking Trojans, data extortion, credential selling on dark web marketplaces. |
| **Insider Threat** | Varies (Low to High) | Low (Uses existing internal access) | Revenge, grievance, financial gain, accidental/negligence. | Sensitive internal databases, source code, trade secrets. Bypasses perimeter controls by leveraging authorized credentials. |
| **Hacktivist** | Medium | Low to Moderate | Political, social, or environmental ideology. | Website defacement, Distributed Denial of Service (DDoS), leaking embarrassing internal emails. |
| **Script Kiddie** | Low | Low (Open-source tools) | Notoriety, curiosity, thrills, bragging rights. | Publicly available exploit scripts, automated port scanners, off-the-shelf DDoS tools. |
| **Competitors** | Moderate to High | Moderate to High | Corporate espionage, commercial advantage, theft of IP. | Product roadmaps, customer lists, proprietary algorithms. |
| **Shadow IT** | Low to Moderate | Internal department funds | Convenience, productivity workarounds. | Unapproved cloud SaaS apps, unsanctioned network equipment, creating unmonitored blind spots. |

---

## Threat Actor Attributes
- **Internal vs. External:** Internal actors already possess authenticated access and physical or logical proximity; external actors must penetrate external perimeters.
- **Resources & Funding:** Determines how long an actor can sustain an attack campaign (e.g., nation-states maintain multi-year persistent footholds).
- **Sophistication:** Ranges from using pre-packaged automated scripts to engineering novel hardware implants and multi-stage zero-day chains.
"""

    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.2 - Threat Vectors & Attack Surfaces.md"] = """# 2.2 Threat Vectors & Attack Surfaces

## 1. Threat Vectors (Pathways of Attack)
A threat vector is the pathway or mechanism an adversary uses to gain unauthorized access or deliver a payload.

- **Email & Messaging:** The #1 primary attack vector globally (phishing, malicious macro attachments, link-based credential harvesting).
- **Web & Browsing:** Drive-by downloads, compromised third-party JavaScript libraries, watering hole attacks.
- **Wireless Networks:** Unsecured Wi-Fi, rogue APs, Bluetooth attacks (bluesnarfing).
- **Removable Media:** USB flash drive drops (Baiting), rogue Rubber Ducky keystroke injection devices.
- **Supply Chain:** Compromising an upstream software vendor (e.g., SolarWinds Orion backdoor) or third-party hardware provider to breach downstream clients.
- **Cloud & Shadow IT:** Misconfigured cloud storage buckets (e.g., public AWS S3 buckets), unmonitored SaaS accounts.

---

## 2. Attack Surfaces
An attack surface is the total sum of all reachable entry points, interfaces, and vulnerabilities where an unauthorized user can try to enter or extract data.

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
1. **Port & Service Hardening:** Close all non-essential ports; disable unused network protocols and daemons.
2. **Principle of Least Privilege (PoLP):** Restrict user and service account privileges to only what is strictly necessary.
3. **Application Allowlisting:** Permit only explicitly approved and cryptographically hashed software binaries to run.
4. **Network Segmentation:** Isolate sensitive databases and management planes from public-facing or user subnets.
5. **Removing Default Credentials:** Force password changes immediately upon device deployment.
"""

    notes["02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.3 - Vulnerability Types & Exposures.md"] = """# 2.3 Vulnerability Types & Exposures

## 1. Memory & Application Vulnerabilities
- **Buffer Overflow:** Writing more data into a fixed-length memory buffer than it can hold, overflowing adjacent memory registers to execute arbitrary code or crash the application.
- **Integer Overflow:** An arithmetic operation attempts to create a numeric value that falls outside the range of representable values, causing integer wrapping and logic bypass.
- **Race Condition (TOCTOU - Time-of-Check to Time-of-Use):** An exploit where an attacker manipulates system state between when a security check is performed and when the checked resource is actually accessed.
- **Memory Injection (DLL Injection):** Forcing a legitimate running process to load a malicious Dynamic Link Library (DLL), running under the target process's privileges.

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

---

## 3. Operational & Environmental Vulnerabilities
- **Zero-Day Vulnerability:** A flaw unknown to the vendor/public with zero days since discovery; no official vendor patch exists yet.
- **End-of-Life (EOL) / End-of-Service-Life (EOSL):** Software or hardware no longer receiving vendor security patches or updates.
- **Default Configurations:** Unchanged manufacturer default passwords, default SNMP community strings (`public`), or pre-enabled debugging features.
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
        # 2.1 Threat Actors
        (
            "What distinguishes an Advanced Persistent Threat (APT) / Nation-State actor from other threat actors?",
            "APTs are <b>government-sponsored, highly funded, exceptionally sophisticated</b>, and focus on long-term cyber espionage or strategic infrastructure disruption with stealthy persistence, often utilizing zero-day exploits.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is the primary motivation of an Organized Crime cyber threat group?",
            "<b>Financial gain</b> (e.g., ransomware deployment, extortion, dark web credential selling, financial fraud).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "Why do Insider Threats represent one of the most dangerous threat vectors?",
            "Insiders <b>already have authorized legitimate credentials and physical/logical access</b>, allowing them to bypass external perimeter security controls without raising immediate intrusion alerts.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is a Hacktivist?",
            "A threat actor motivated by <b>political, environmental, or social ideology</b> (frequently engaging in website defacement, data leaks, or DDoS attacks).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        (
            "What is Shadow IT and what security risk does it introduce?",
            "Information technology systems, software, or cloud services deployed by employees or departments <b>without IT or security team approval</b>, creating unmonitored blind spots and unmanaged attack surfaces.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.1 ThreatActors"
        ),
        # 2.2 Threat Vectors & Attack Surfaces
        (
            "What is the difference between a Threat Vector and an Attack Surface?",
            "<b>Threat Vector:</b> The specific path or mechanism used to deliver an attack (e.g., phishing email, malicious USB).<br><br><b>Attack Surface:</b> The total sum of all reachable entry points and vulnerabilities exposed to potential adversaries across an environment.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 ThreatVectors"
        ),
        (
            "What is a Supply Chain Attack?",
            "An attack where adversaries compromise an upstream vendor, supplier, or software dependency (e.g., SolarWinds Orion) to inject malicious code that distributes downstream into client networks.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.2 SupplyChain"
        ),
        # 2.3 Vulnerability Types
        (
            "What is a Buffer Overflow vulnerability?",
            "An application bug occurring when software writes more data to a fixed-size memory buffer than allocated, overflowing into adjacent memory space and potentially allowing arbitrary code execution.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is a Race Condition (TOCTOU)?",
            "<b>Time-of-Check to Time-of-Use</b>: A vulnerability where an attacker alters a system resource or state during the microsecond gap between when permissions are checked and when the action is executed.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 Vulnerabilities"
        ),
        (
            "What is SQL Injection (SQLi) and what is its primary programmatic defense?",
            "An attack injecting malicious SQL syntax into user input to alter database query logic.<br><br><b>Primary Defense:</b> <b>Parameterized Queries (Prepared Statements)</b>, which treat user input strictly as data, never executable SQL code.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Cross-Site Scripting (XSS) and how does Stored XSS differ from Reflected XSS?",
            "XSS injects malicious client-side JavaScript into web applications to run in victim browsers.<br><br><b>Stored XSS:</b> Script is saved permanently in the server database (e.g., forum post) and sent to all viewers.<br><b>Reflected XSS:</b> Script is reflected immediately in an HTTP response (e.g., malicious URL parameter).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Cross-Site Request Forgery (CSRF)?",
            "An exploit that tricks an authenticated victim's web browser into transmitting unauthorized commands/requests to a trusted website where the user is currently logged in.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Server-Side Request Forgery (SSRF)?",
            "An attack where the backend web server is manipulated into sending unauthorized requests to internal network resources or cloud metadata services (e.g., `169.254.169.254`) that are inaccessible from the public internet.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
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
            "What is the difference between Spear Phishing and Whaling?",
            "<b>Spear Phishing:</b> Highly customized phishing targeting a specific individual, group, or department using researched intelligence.<br><br><b>Whaling:</b> A targeted spear-phishing attack specifically directed against high-level corporate executives (e.g., CEO, CFO, board members).",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "What is a Watering Hole Attack?",
            "An attack where adversaries compromise a legitimate third-party website known to be routinely visited by employees of a target organization in order to infect them.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),
        (
            "In social engineering, what psychological principles are attackers abusing when they claim an account will be permanently deleted in 15 minutes unless verified?",
            "<b>Urgency</b> and <b>Scarcity / Fear</b>.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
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
            "What is a Directory Traversal (Path Traversal) attack and what indicator appears in server logs?",
            "An exploit allowing attackers to access restricted files and directories outside the web server's root folder.<br><br><b>Log Indicator:</b> Dot-dot-slash patterns: <b>'../../../../etc/passwd'</b> or <b>'..\\..\\windows\\win.ini'</b>.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is XML External Entity (XXE) injection?",
            "A vulnerability where an application parses XML input from an untrusted source, allowing attackers to reference external entities to disclose internal files, perform SSRF, or cause denial of service.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.3 WebAttacks"
        ),
        (
            "What is Typosquatting (URL Hijacking)?",
            "Registering domain names that are common misspellings or typographical errors of well-known legitimate websites (e.g., `exampel.com` instead of `example.com`) to harvest credentials or distribute malware.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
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
        (
            "What is Business Email Compromise (BEC)?",
            "A targeted spear-phishing attack where an attacker impersonates a company executive, attorney, or trusted vendor to trick an authorized employee (usually in finance/accounting) into wiring funds or redirecting payroll.",
            "SY0-701 SY0-701::Domain2 SY0-701::2.4 SocialEngineering"
        ),

    ]
    return cards

if __name__ == "__main__":
    print(f"Domain 2: {len(get_domain2_notes())} notes, {len(get_domain2_flashcards())} cards")
