import os

def get_reference_notes():
    notes = {}

    notes["06 - Reference and Cheat Sheets/CompTIA Security+ Ports and Protocols Master Reference.md"] = """# CompTIA Security+ Ports & Protocols Master Reference

| Port Number | Protocol Name | Transport | Purpose & Security Context | Insecure Alternative |
| :--- | :--- | :--- | :--- | :--- |
| **20, 21** | **FTP** (File Transfer Protocol) | TCP | Cleartext file transfer; sends credentials in plaintext. | Replace with **SFTP** or **FTPS** |
| **22** | **SSH / SFTP** | TCP | Secure Shell for encrypted terminal access; SFTP for encrypted file transfer via SSH. | Replaces Telnet & FTP |
| **23** | **Telnet** | TCP | Insecure cleartext terminal emulation. | Replace with **SSH** |
| **25** | **SMTP** (Simple Mail Transfer Protocol) | TCP | Transferring email between mail servers (MTAs). | Use SMTPS (465/587) |
| **49** | **TACACS+** | TCP | Cisco centralized AAA protocol; **encrypts entire payload**. | RADIUS (UDP 1812/1813) |
| **53** | **DNS / DNSSEC** | TCP/UDP | Domain name resolution. DNSSEC adds cryptographic signature verification. | Standard unauthenticated DNS |
| **67, 68** | **DHCP** | UDP | Dynamic Host Configuration (67 server, 68 client). Protected via DHCP Snooping. | Rogue DHCP risk |
| **69** | **TFTP** (Trivial FTP) | UDP | Lightweight, unauthenticated, unencrypted file transfer (router boot images). | Secure FTP |
| **80** | **HTTP** | TCP | Cleartext web communication. | Replace with **HTTPS** |
| **88** | **Kerberos** | TCP/UDP | Network authentication protocol in Active Directory using symmetric key tickets. | NTLM |
| **110** | **POP3** | TCP | Cleartext email retrieval. | Replace with **POP3S (995)** |
| **123** | **NTP** (Network Time Protocol) | UDP | Clock synchronization across network devices (essential for Kerberos and log correlation). | Insecure time sources |
| **137-139**| **NetBIOS** | UDP/TCP | Legacy Windows name resolution and session management. | Disable on modern nets |
| **143** | **IMAP** | TCP | Cleartext email retrieval and server management. | Replace with **IMAPS (993)** |
| **161, 162**| **SNMP / SNMPv3** | UDP | Network monitoring (161 queries, 162 traps). **SNMPv3 adds encryption and auth**. | SNMPv1, SNMPv2c |
| **389** | **LDAP** | TCP/UDP | Cleartext directory queries. | Replace with **LDAPS (636)** |
| **443** | **HTTPS** | TCP | Secure HTTP encrypted via TLS 1.2 / TLS 1.3. | HTTP (80) |
| **445** | **SMB** (Server Message Block) | TCP | Windows file sharing and IPC. Highly targeted by exploits (EternalBlue/WannaCry). | SMBv1 |
| **465 / 587**| **SMTPS / Message Submission** | TCP | Secure email transmission using TLS. | SMTP (25) |
| **636** | **LDAPS** (LDAP over TLS) | TCP | Encrypted Active Directory / directory service lookups. | LDAP (389) |
| **993** | **IMAPS** (IMAP over TLS) | TCP | Encrypted email mailbox synchronization. | IMAP (143) |
| **995** | **POP3S** (POP3 over TLS) | TCP | Encrypted email retrieval. | POP3 (110) |
| **1433** | **Microsoft SQL Server** | TCP | Default MS SQL database communication port. | Cleartext DB access |
| **1521** | **Oracle Database** | TCP | Default Oracle database listener port. | Cleartext DB access |
| **1812, 1813**| **RADIUS** | UDP | Centralized AAA standard (1812 Authentication, 1813 Accounting). Encrypts password only. | Legacy PAP |
| **3306** | **MySQL Database** | TCP | Default MySQL and MariaDB listener port. | Cleartext DB access |
| **3389** | **RDP** (Remote Desktop Protocol) | TCP/UDP | Microsoft remote desktop graphical management. | VNC (insecure) |
| **5060, 5061**| **SIP / SIPS** | TCP/UDP | Session Initiation Protocol for VoIP signaling (5060 cleartext, 5061 TLS). | Cleartext SIP |
| **6514** | **Syslog over TLS** | TCP | Secure encrypted transmission of system log events. | Syslog over UDP 514 |
"""

    notes["06 - Reference and Cheat Sheets/CompTIA Security+ SY0-701 Acronym Master List.md"] = """# CompTIA Security+ SY0-701 Acronym Master List

- **AAA:** Authentication, Authorization, and Accounting
- **ABAC:** Attribute-Based Access Control
- **ACL:** Access Control List
- **AES:** Advanced Encryption Standard
- **ALE:** Annualized Loss Expectancy
- **AP:** Access Point
- **APT:** Advanced Persistent Threat
- **ARO:** Annualized Rate of Occurrence
- **AUP:** Acceptable Use Policy
- **AV:** Asset Value
- **BIA:** Business Impact Analysis
- **CA:** Certificate Authority
- **CAB:** Change Advisory Board
- **CASB:** Cloud Access Security Broker
- **CIA:** Confidentiality, Integrity, Availability
- **CIS:** Center for Internet Security
- **CRL:** Certificate Revocation List
- **CSR:** Certificate Signing Request
- **CSRF:** Cross-Site Request Forgery
- **CVSS:** Common Vulnerability Scoring System
- **DAC:** Discretionary Access Control
- **DAST:** Dynamic Application Security Testing
- **DDoS:** Distributed Denial of Service
- **DLP:** Data Loss Prevention
- **DPO:** Data Protection Officer
- **DR:** Disaster Recovery
- **EDR:** Endpoint Detection and Response
- **EF:** Exposure Factor
- **EOL / EOSL:** End of Life / End of Service Life
- **GDPR:** General Data Protection Regulation
- **HOTP:** HMAC-based One-Time Password
- **IAM:** Identity and Access Management
- **IaaS:** Infrastructure as a Service
- **IdP:** Identity Provider
- **IOC:** Indicator of Compromise
- **IPS / IDS:** Intrusion Prevention System / Intrusion Detection System
- **IPsec:** Internet Protocol Security
- **ISA:** Interconnection Security Agreement
- **JSON / JWT:** JavaScript Object Notation / JSON Web Token
- **KDC:** Key Distribution Center
- **MAC:** Mandatory Access Control (or Media Access Control)
- **MFA:** Multi-Factor Authentication
- **MOU / MOA:** Memorandum of Understanding / Memorandum of Agreement
- **MTBF:** Mean Time Between Failures
- **MTTR:** Mean Time to Repair
- **NDA:** Non-Disclosure Agreement
- **NGFW:** Next-Generation Firewall
- **NIST:** National Institute of Standards and Technology
- **OCSP:** Online Certificate Status Protocol
- **OIDC:** OpenID Connect
- **PaaS:** Platform as a Service
- **PAM:** Privileged Access Management
- **PCI DSS:** Payment Card Industry Data Security Standard
- **PFS:** Perfect Forward Secrecy
- **PKI:** Public Key Infrastructure
- **RA:** Registration Authority
- **RAID:** Redundant Array of Independent Disks
- **RBAC:** Role-Based Access Control
- **RFC:** Request for Change (or Request for Comments)
- **RPO:** Recovery Point Objective
- **RTO:** Recovery Time Objective
- **SaaS:** Software as a Service
- **SAML:** Security Assertion Markup Language
- **SAST:** Static Application Security Testing
- **SIEM:** Security Information and Event Management
- **SLA:** Service Level Agreement
- **SLE:** Single Loss Expectancy
- **SOAR:** Security Orchestration, Automation, and Response
- **SOC:** Security Operations Center (or System and Organization Controls)
- **SPF:** Sender Policy Framework
- **SQLi:** Structured Query Language Injection
- **SSO:** Single Sign-On
- **SSRF:** Server-Side Request Forgery
- **STIG:** Security Technical Implementation Guide
- **TACACS+:** Terminal Access Controller Access-Control System Plus
- **TLS:** Transport Layer Security
- **TOTP:** Time-based One-Time Password
- **VLAN:** Virtual Local Area Network
- **VPN:** Virtual Private Network
- **WAF:** Web Application Firewall
- **XDR:** Extended Detection and Response
- **XSS:** Cross-Site Scripting
- **ZTNA:** Zero Trust Network Access
"""

    notes["06 - Reference and Cheat Sheets/CompTIA Security+ Exam Formulas Cheat Sheet.md"] = """# CompTIA Security+ Exam Formulas & Calculations

## 1. Quantitative Risk Assessment Calculations

### A. Single Loss Expectancy (SLE)
$$\\text{SLE} = \\text{Asset Value (AV)} \\times \\text{Exposure Factor (EF)}$$
- **Asset Value (AV):** Cost to replace or reconstruct the asset.
- **Exposure Factor (EF):** Decimal percentage of damage caused by the realized threat (0.0 to 1.0).
- *Scenario:* Server worth \\$50,000 suffers 20% loss during water leak.
  $$\\text{SLE} = \\$50,000 \\times 0.20 = \\$10,000$$

### B. Annualized Loss Expectancy (ALE)
$$\\text{ALE} = \\text{SLE} \\times \\text{Annualized Rate of Occurrence (ARO)}$$
- **ARO:** How many times the incident is expected to happen per year.
  - Happens once every 2 years: $\\text{ARO} = 0.5$
  - Happens once every 5 years: $\\text{ARO} = 0.2$
  - Happens 4 times a year: $\\text{ARO} = 4.0$
- *Scenario:* $\\text{SLE} = \\$10,000$; leaks happen once every 4 years ($\\text{ARO} = 0.25$).
  $$\\text{ALE} = \\$10,000 \\times 0.25 = \\$2,500 / \\text{year}$$

### C. Safeguard Cost-Benefit Calculation
$$\\text{Cost Benefit} = (\\text{ALE before Safeguard} - \\text{ALE after Safeguard}) - \\text{Annual Cost of Safeguard}$$
- If Cost Benefit is positive, deploy the safeguard. If negative, the safeguard costs more than the loss it prevents.

---

## 2. Business Continuity & Reliability Metrics
- **RTO (Recovery Time Objective):** Maximum duration system can be down.
- **RPO (Recovery Point Objective):** Maximum age of files that must be recovered (how many hours of data loss are tolerable).
- **MTBF (Mean Time Between Failures):**
  $$\\text{MTBF} = \\frac{\\text{Total Operational Hours}}{\\text{Number of Failures}}$$
- **MTTR (Mean Time to Repair):**
  $$\\text{MTTR} = \\frac{\\text{Total Downtime Hours}}{\\text{Number of Repairs}}$$
- **Availability Percentage:**
  $$\\text{Availability} = \\frac{\\text{MTBF}}{\\text{MTBF} + \\text{MTTR}} \\times 100\\%$$
"""

    notes["06 - Reference and Cheat Sheets/Performance-Based Questions (PBQ) Strategy Guide.md"] = """# Performance-Based Questions (PBQ) Strategy Guide

## Overview of PBQs on Security+ SY0-701
At the beginning of your exam, you will encounter **2 to 5 Performance-Based Questions (PBQs)** before the standard multiple-choice questions. PBQs test practical skills using interactive simulations, drop-down configuration tables, and terminal/log analysis.

> [!TIP] Professor Messer Time Management Tip
> If you encounter an intimidating, multi-part PBQ as Question 1, **flag it, skip it, and proceed through the multiple-choice questions first**. Return to the PBQs in your final 30 minutes. This prevents panicking and ensures you answer all standard questions.

---

## Common PBQ Types & Solving Techniques

### 1. Firewall Access Control List (ACL) Configuration
- You are shown a network diagram with an untrusted client, web server in a DMZ, internal database, and management subnet.
- **Rules to Remember:**
  - Firewalls process rules **top-down**; first matching rule takes effect.
  - Final rule must always be **Implicit Deny (Deny Any Any)**.
  - Inbound web traffic: Permit `Src: Any`, `Dst: Web_Server_IP`, `Port: 443 (HTTPS)`.
  - Web server to database: Permit `Src: Web_Server_IP`, `Dst: DB_IP`, `Port: 1433/3306`.
  - Drop all direct external access to internal subnets.

### 2. Matching Attacks to Network Logs & Headers
- **SQLi in HTTP GET Log:** Look for `' OR 1=1`, `UNION SELECT`, `--`, `%27%20OR`.
- **XSS in URL or Form Log:** Look for `<script>`, `alert()`, `document.cookie`, `<img> onerror=`.
- **Path Traversal Log:** Look for `../../etc/passwd` or `..\\\\..\\\\boot.ini`.
- **ARP Poisoning in Arp Table:** Two different IP addresses associated with the **identical MAC address**.
- **Brute Force / Password Spraying in Auth Log:**
  - *Brute Force:* Many failed login events against a *single account* with different passwords.
  - *Password Spraying:* One failed login event across *many different usernames* within seconds.

### 3. Securing a Wireless Access Point
- Choose **WPA3-Enterprise** (or WPA3-Personal if enterprise server unavailable).
- Authentication: 802.1X with central **RADIUS server (Port 1812)**.
- Disable **WPS (Wi-Fi Protected Setup)** immediately (vulnerable to brute force).
- Disable legacy protocols (WEP, WPA, TKIP).
- Adjust power transmission levels to prevent signal bleed outside building boundaries.

### 4. Incident Response Host Isolation
- When malware is detected on a workstation, choose: **Disconnect network cable or disable Wi-Fi adapter (Network Isolation)**.
- **DO NOT reboot or power off the machine**, as this destroys volatile RAM evidence needed for forensic investigation (Order of Volatility!).
"""

    notes["Anki Decks/README - Anki Import Guide.md"] = """# Anki Import Guide for CompTIA Security+ SY0-701

This directory contains pristine **TSV (Tab-Separated Values)** files specifically prepared for importing into **Anki** (Desktop, Web, AnkiDroid, or AnkiMobile).

---

## Available Decks

| File Name | Topic / Scope | Card Count |
| :--- | :--- | :--- |
| `CompTIA_Security_Plus_SY0-701_Master_Deck.tsv` | Complete Full Exam Syllabus (All Domains + Ports + Acronyms + Formulas) | 120+ |
| `Domain_1_General_Security_Concepts.tsv` | Domain 1: Controls, Zero Trust, PKI, Cryptography | 24 |
| `Domain_2_Threats_Vulnerabilities_and_Mitigations.tsv` | Domain 2: Malware, Social Eng, Attacks, Vulnerabilities | 23 |
| `Domain_3_Security_Architecture.tsv` | Domain 3: Cloud, Network Design, Data Protection, Resilience | 17 |
| `Domain_4_Security_Operations.tsv` | Domain 4: Hardening, IAM, Forensics, IR, Personnel | 21 |
| `Domain_5_Security_Program_Management_and_Oversight.tsv` | Domain 5: Governance, Risk, Agreements, Compliance, SOC | 11 |
| `Common_Ports_and_Protocols.tsv` | Master Ports & Protocols Drill Deck | 25 |
| `Acronyms_and_Definitions.tsv` | High-Yield Security+ Acronyms | 30 |
| `Exam_Formulas_and_Calculations.tsv` | SLE, ARO, ALE, MTBF, MTTR Calculations | 6 |

---

## Step-by-Step Import Instructions (Anki Desktop)

1. Open **Anki**.
2. Click **File** ➔ **Import...** (or press `Ctrl + I`).
3. Navigate to this `Anki Decks/` folder inside your Obsidian vault:
   `D:\\Vaults\\CompTIA Security+ SY0-701\\Anki Decks\\`
4. Select the desired `.tsv` file (e.g., `CompTIA_Security_Plus_SY0-701_Master_Deck.tsv`).
5. In the Anki Import Dialog window:
   - **Type:** `Basic`
   - **Deck:** Choose or create a deck named `CompTIA Security+ SY0-701`
   - **Field separator:** Set to `Tab`
   - **Allow HTML in fields:** Ensure this box is **CHECKED** (Our cards use clean HTML tags `<b>` and `<br>` for beautiful multi-line formatting).
   - **Field mapping:**
     - Field 1 ➔ **Front**
     - Field 2 ➔ **Back**
     - Field 3 ➔ **Tags**
6. Click **Import**.

---

## Recommended Daily Review Strategy
- Set new cards per day to **15 - 20**.
- Complete all daily reviews without skipping.
- Tag filters in Anki can be used to study specific sub-objectives (e.g., `tag:SY0-701::4.5` for Identity & Access Management).
"""

    return notes


def get_ports_flashcards():
    cards = [
        ("What port and protocol are used by SSH and SFTP?", "<b>Port 22 (TCP)</b>.<br>Provides encrypted remote command line access (SSH) and secure file transfer (SFTP).", "SY0-701 Ports Security+"),
        ("What port does insecure Telnet use?", "<b>Port 23 (TCP)</b>.<br>Transmits terminal communications in cleartext (should be replaced by SSH).", "SY0-701 Ports Security+"),
        ("What port does DNS use and what protocol adds cryptographic integrity?", "<b>Port 53 (TCP/UDP)</b>.<br><b>DNSSEC</b> adds cryptographic digital signatures to ensure DNS response integrity.", "SY0-701 Ports Security+"),
        ("What port does TACACS+ use and what makes it distinct from RADIUS?", "<b>Port 49 (TCP)</b>.<br>TACACS+ separates Authentication, Authorization, and Accounting (AAA), and <b>encrypts the entire packet payload</b>.", "SY0-701 Ports Security+"),
        ("What ports are used by standard RADIUS authentication and accounting?", "<b>UDP Port 1812 (Authentication)</b> and <b>UDP Port 1813 (Accounting)</b>.<br>(Legacy ports: 1645/1646). Encrypts only the password.", "SY0-701 Ports Security+"),
        ("What port does Kerberos use in Active Directory environments?", "<b>Port 88 (TCP/UDP)</b>.<br>Issues Ticket Granting Tickets (TGT) and service tickets from the Key Distribution Center (KDC).", "SY0-701 Ports Security+"),
        ("What is the difference between LDAP and LDAPS ports?", "<b>LDAP:</b> Port <b>389 (TCP)</b> - Cleartext directory lookups.<br><b>LDAPS:</b> Port <b>636 (TCP)</b> - Encrypted directory lookups over TLS.", "SY0-701 Ports Security+"),
        ("What ports are used by insecure HTTP and secure HTTPS?", "<b>HTTP:</b> Port <b>80 (TCP)</b>.<br><b>HTTPS:</b> Port <b>443 (TCP)</b> (encrypted via TLS).", "SY0-701 Ports Security+"),
        ("What ports are used by insecure SMTP and secure SMTPS?", "<b>SMTP:</b> Port <b>25 (TCP)</b>.<br><b>SMTPS:</b> Port <b>465 or 587 (TCP)</b> using TLS encryption.", "SY0-701 Ports Security+"),
        ("What ports are used by insecure IMAP and secure IMAPS?", "<b>IMAP:</b> Port <b>143 (TCP)</b>.<br><b>IMAPS:</b> Port <b>993 (TCP)</b> using TLS encryption.", "SY0-701 Ports Security+"),
        ("What ports are used by insecure POP3 and secure POP3S?", "<b>POP3:</b> Port <b>110 (TCP)</b>.<br><b>POP3S:</b> Port <b>995 (TCP)</b> using TLS encryption.", "SY0-701 Ports Security+"),
        ("What port is used by Microsoft Remote Desktop Protocol (RDP)?", "<b>Port 3389 (TCP/UDP)</b>.<br>Enables graphical remote desktop sessions.", "SY0-701 Ports Security+"),
        ("What port is used by Microsoft Server Message Block (SMB)?", "<b>Port 445 (TCP)</b>.<br>Used for file sharing, printers, and IPC in Windows networks.", "SY0-701 Ports Security+"),
        ("What port does SNMP use for queries and traps, and which version adds encryption?", "<b>UDP Port 161 (Manager queries)</b> and <b>UDP Port 162 (Agent traps)</b>.<br><b>SNMPv3</b> adds confidentiality (encryption) and message authentication.", "SY0-701 Ports Security+"),
        ("What port does NTP (Network Time Protocol) use?", "<b>Port 123 (UDP)</b>.<br>Synchronizes system clocks, vital for Kerberos ticketing and log correlation.", "SY0-701 Ports Security+"),
        ("What port is used by secure Syslog over TLS?", "<b>Port 6514 (TCP)</b>.<br>(Standard insecure syslog uses UDP 514).", "SY0-701 Ports Security+"),
        ("What port does TFTP (Trivial File Transfer Protocol) use?", "<b>Port 69 (UDP)</b>.<br>Very simple, unauthenticated file transfer often used for network device firmware boots.", "SY0-701 Ports Security+"),
        ("What port does Microsoft SQL Server communicate on by default?", "<b>Port 1433 (TCP)</b>.", "SY0-701 Ports Security+"),
        ("What port does MySQL communicate on by default?", "<b>Port 3306 (TCP)</b>.", "SY0-701 Ports Security+"),
        ("What port does Oracle Database communicate on by default?", "<b>Port 1521 (TCP)</b>.", "SY0-701 Ports Security+"),
        ("What ports are used by DHCP server and client?", "<b>UDP 67 (Server)</b> and <b>UDP 68 (Client)</b>.", "SY0-701 Ports Security+"),
        ("What ports are used by SIP and secure SIPS for VoIP signaling?", "<b>SIP:</b> Port <b>5060 (TCP/UDP)</b>.<br><b>SIPS:</b> Port <b>5061 (TCP)</b> over TLS.", "SY0-701 Ports Security+"),
        ("What ports are used by standard FTP control and data channels?", "<b>Port 21 (TCP - Control)</b> and <b>Port 20 (TCP - Active Data)</b>.", "SY0-701 Ports Security+"),
        ("What port is used by FTPS (FTP over SSL/TLS)?", "<b>Port 989/990 (TCP)</b>.<br>(Note: SFTP uses SSH on port 22).", "SY0-701 Ports Security+"),
        ("What ports were used by legacy NetBIOS?", "<b>UDP 137 (Name Service), UDP 138 (Datagram), TCP 139 (Session Service)</b>.", "SY0-701 Ports Security+"),
    ]
    return cards


def get_acronyms_flashcards():
    cards = [
        ("What does CIA stand for in information security?", "<b>Confidentiality, Integrity, and Availability</b>.", "SY0-701 Acronyms Security+"),
        ("What does AAA stand for in network access control?", "<b>Authentication, Authorization, and Accounting</b>.", "SY0-701 Acronyms Security+"),
        ("What does EDR stand for and what is its role?", "<b>Endpoint Detection and Response</b>: Continuous behavioral monitoring and automated threat containment on endpoints.", "SY0-701 Acronyms Security+"),
        ("What does XDR stand for?", "<b>Extended Detection and Response</b>: Multi-vector telemetry integration (endpoints, cloud, identity, network).", "SY0-701 Acronyms Security+"),
        ("What does SIEM stand for?", "<b>Security Information and Event Management</b>: Centralized log aggregation, normalization, correlation, and alerting.", "SY0-701 Acronyms Security+"),
        ("What does SOAR stand for?", "<b>Security Orchestration, Automation, and Response</b>: Automated incident mitigation workflows and playbooks.", "SY0-701 Acronyms Security+"),
        ("What does PKI stand for?", "<b>Public Key Infrastructure</b>: Framework of hardware, software, and policies managing digital certificates.", "SY0-701 Acronyms Security+"),
        ("What does CRL stand for?", "<b>Certificate Revocation List</b>: A static list of revoked certificates published by a CA.", "SY0-701 Acronyms Security+"),
        ("What does OCSP stand for?", "<b>Online Certificate Status Protocol</b>: Real-time query to check certificate validity status.", "SY0-701 Acronyms Security+"),
        ("What does CSR stand for in PKI?", "<b>Certificate Signing Request</b>: An application file sent to a CA containing the applicant's public key.", "SY0-701 Acronyms Security+"),
        ("What does MFA stand for and what is its rule?", "<b>Multi-Factor Authentication</b>: Requiring two or more factors from *different* authentication categories.", "SY0-701 Acronyms Security+"),
        ("What does RBAC stand for?", "<b>Role-Based Access Control</b>: Permissions assigned to defined job roles rather than individual users.", "SY0-701 Acronyms Security+"),
        ("What does ABAC stand for?", "<b>Attribute-Based Access Control</b>: Dynamic permissions evaluated using subject, object, action, and environment attributes.", "SY0-701 Acronyms Security+"),
        ("What does MAC stand for in access control models?", "<b>Mandatory Access Control</b>: Operating system assigns access based on fixed security clearance labels.", "SY0-701 Acronyms Security+"),
        ("What does DAC stand for in access control models?", "<b>Discretionary Access Control</b>: Resource owner determines permissions.", "SY0-701 Acronyms Security+"),
        ("What does DLP stand for?", "<b>Data Loss Prevention</b>: Systems that detect and block unauthorized transmission of sensitive data.", "SY0-701 Acronyms Security+"),
        ("What does WAF stand for and at what layer does it operate?", "<b>Web Application Firewall</b>: Operates at <b>Layer 7</b> to protect web servers from HTTP attacks (SQLi, XSS).", "SY0-701 Acronyms Security+"),
        ("What does ZTNA stand for?", "<b>Zero Trust Network Access</b>: Secure access model enforcing explicit verification before granting access to specific applications.", "SY0-701 Acronyms Security+"),
        ("What does SAST stand for in application security?", "<b>Static Application Security Testing</b>: White-box analysis of source code at rest without executing it.", "SY0-701 Acronyms Security+"),
        ("What does DAST stand for in application security?", "<b>Dynamic Application Security Testing</b>: Black-box testing of a running application from outside.", "SY0-701 Acronyms Security+"),
        ("What does CVSS stand for?", "<b>Common Vulnerability Scoring System</b>: Standardized metric (0.0 to 10.0) measuring vulnerability severity.", "SY0-701 Acronyms Security+"),
        ("What does SAML stand for?", "<b>Security Assertion Markup Language</b>: XML-based standard for federated single sign-on (SSO).", "SY0-701 Acronyms Security+"),
        ("What does OIDC stand for?", "<b>OpenID Connect</b>: An identity authentication layer built on top of OAuth 2.0 using JWTs.", "SY0-701 Acronyms Security+"),
        ("What does RTO stand for?", "<b>Recovery Time Objective</b>: Maximum allowable system outage duration after disaster.", "SY0-701 Acronyms Security+"),
        ("What does RPO stand for?", "<b>Recovery Point Objective</b>: Maximum acceptable data loss measured back in time from outage.", "SY0-701 Acronyms Security+"),
        ("What does MTBF stand for?", "<b>Mean Time Between Failures</b>: Average operational lifespan between hardware failures.", "SY0-701 Acronyms Security+"),
        ("What does MTTR stand for?", "<b>Mean Time to Repair</b>: Average time taken to fix or restore a failed system.", "SY0-701 Acronyms Security+"),
        ("What does SLA stand for?", "<b>Service Level Agreement</b>: Contractual guarantee of service performance and uptime.", "SY0-701 Acronyms Security+"),
        ("What does ISA stand for in enterprise agreements?", "<b>Interconnection Security Agreement</b>: Technical agreement specifying requirements for interconnecting partner networks.", "SY0-701 Acronyms Security+"),
        ("What does CAB stand for in change management?", "<b>Change Advisory Board</b>: Committee that reviews and approves proposed system changes.", "SY0-701 Acronyms Security+"),
    ]
    return cards


def get_formulas_flashcards():
    cards = [
        (
            "What is the formula for Single Loss Expectancy (SLE)?",
            "<b>SLE = Asset Value (AV) × Exposure Factor (EF)</b><br><br>Where AV is the total dollar value of the asset and EF is the percentage loss caused by a realized threat.",
            "SY0-701 Formulas Calculations"
        ),
        (
            "What is the formula for Annualized Loss Expectancy (ALE)?",
            "<b>ALE = SLE × ARO (Annualized Rate of Occurrence)</b><br><br>Represents total projected financial loss per year for a given risk.",
            "SY0-701 Formulas Calculations"
        ),
        (
            "If a server worth $80,000 has an Exposure Factor of 25% and an incident is expected once every 2 years, calculate SLE and ALE.",
            "<b>SLE</b> = $80,000 × 0.25 = <b>$20,000</b><br><b>ARO</b> = 1 / 2 = <b>0.5</b><br><b>ALE</b> = $20,000 × 0.5 = <b>$10,000 / year</b>.",
            "SY0-701 Formulas Calculations"
        ),
        (
            "What is the formula for calculating Safeguard Cost-Benefit?",
            "<b>Annual Benefit = (ALE_before - ALE_after) - Annual_Cost_of_Safeguard</b><br><br>If positive, the control is financially justified. If negative, the control costs more than it saves.",
            "SY0-701 Formulas Calculations"
        ),
        (
            "What is the formula for Mean Time Between Failures (MTBF)?",
            "<b>MTBF = Total Operational Hours / Number of Failures</b><br><br>Measures hardware reliability.",
            "SY0-701 Formulas Calculations"
        ),
        (
            "What is the formula for Mean Time to Repair (MTTR)?",
            "<b>MTTR = Total Maintenance Downtime Hours / Number of Repairs</b><br><br>Measures maintainability and recovery speed.",
            "SY0-701 Formulas Calculations"
        ),
    ]
    return cards

if __name__ == "__main__":
    print(f"Reference: {len(get_reference_notes())} notes")

