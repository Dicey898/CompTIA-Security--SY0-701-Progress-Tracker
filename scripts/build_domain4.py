import os

def get_domain4_notes():
    notes = {}
    
    notes["04 - Domain 4 - Security Operations/4.0 - Domain 4 Overview.md"] = """# Domain 4: Security Operations (28% of Examination)

## Overview
Domain 4 is the **single largest and most heavily weighted domain** on the CompTIA Security+ SY0-701 exam, accounting for **28% of the test** (approximately 25 questions).

This domain tests the day-to-day operational execution of security: system hardening, vulnerability management, identity and access management (IAM), log analysis, automation/SOAR, digital forensics, incident response, and personnel security.

---

## Exam Objectives in Domain 4
- [[4.1 - Baseline Security & System Hardening|4.1 Given a scenario, apply common baseline security techniques to computing resources]]
- [[4.2 - Asset Management (Hardware, Software, Data)|4.2 Explain the security implications of proper hardware, software, and data asset management]]
- [[4.3 - Vulnerability Management & Penetration Testing|4.3 Explain various activities associated with vulnerability management]]
- [[4.4 - Modifying Enterprise Security Capabilities|4.4 Given a scenario, modify enterprise capabilities to enhance security]]
- [[4.5 - Identity and Access Management (IAM) & Federation|4.5 Given a scenario, implement and maintain identity and access management controls]]
- [[4.6 - Automation, Orchestration & Secure DevOps|4.6 Explain the importance of automation and orchestration in secure operations]]
- [[4.7 - Forensic Investigation, Logging & Data Sources|4.7 Given a scenario, use appropriate data sources to support an investigation]]
- [[4.8 - Incident Response Procedures & Lifecycle|4.8 Given a scenario, apply appropriate incident response procedures]]
- [[4.9 - Personnel Security & Security Awareness|4.9 Explain the importance of personnel security]]

---

## High-Yield Concepts & Exam Traps
1. **Order of Volatility (Forensics):**
   - Memory and CPU cache disappear upon system shutdown.
   - Sequence: **CPU Registers/Cache ➔ RAM ➔ Paging/Swap ➔ Hard Disk ➔ Remote Logs ➔ Backups/Archives**.
2. **Identity Protocols & Ports:**
   - **Kerberos:** Port 88, Ticket Granting Service (TGS), Ticket Granting Ticket (TGT), Key Distribution Center (KDC).
   - **RADIUS:** UDP 1812 (Auth) & UDP 1813 (Acct); encrypts only the password.
   - **TACACS+:** TCP 49; separates AAA functions; **encrypts the entire packet payload**.
   - **LDAP / LDAPS:** TCP 389 / TCP 636.
3. **802.1X & EAP Methods:**
   - **EAP-TLS:** Highest security; requires digital certificates on **both** the server and the client machine.
   - **PEAP / EAP-TTLS:** Requires a certificate on the server only; client authenticates via a tunneled password (MS-CHAPv2).
4. **Access Control Models:**
   - **DAC:** Resource owner assigns permissions.
   - **MAC:** Security clearance labels matched to data classifications (military/classified).
   - **RBAC:** Access granted based on job role/group membership.
   - **ABAC:** Dynamic access based on attributes (subject, resource, environment like time/IP).
5. **Email Authentication Trio:**
   - **SPF:** DNS TXT record listing IP addresses authorized to send mail for the domain.
   - **DKIM:** Cryptographic public key in DNS used to verify digital signatures on outgoing emails.
   - **DMARC:** Specifies what receiving mail servers should do (none, quarantine, reject) if SPF/DKIM fail.

---
## Related Flashcard Decks
- [[Anki Decks/Domain_4_Security_Operations.tsv|Domain 4 Anki Flashcard TSV]]
- [[Anki Decks/Common_Ports_and_Protocols.tsv|Security+ Ports Deck]]
- [[Anki Decks/CompTIA_Security_Plus_SY0-701_Master_Deck.tsv|Full SY0-701 Master Deck]]
"""

    notes["04 - Domain 4 - Security Operations/4.1 - Baseline Security & System Hardening.md"] = """# 4.1 Baseline Security & System Hardening

## 1. Operating System Hardening Techniques
- **Closing Unused Ports & Disabling Services:** Removing unnecessary attack vectors (e.g., stopping Telnet, FTP, SMBv1).
- **Default Account Management:** Disabling guest accounts, renaming the default `Administrator` account, forcing password changes.
- **CIS Benchmarks & DoD STIGs:** Universally recognized consensus configuration standards used to harden OS, databases, web servers, and hypervisors.
- **Endpoint Detection and Response (EDR):** Goes beyond signature antivirus to monitor behavioral anomalies, process memory, and host event streams in real time.
- **Extended Detection and Response (XDR):** Unifies endpoint telemetry with network, cloud, and identity data into a consolidated response console.

---

## 2. Patch Management Lifecycle
1. **Discovery & Assessment:** Scanning systems to detect missing OS and third-party patches.
2. **Testing:** Deploying patches to an isolated staging/QA environment to verify compatibility.
3. **Approval:** Submitting an RFC to the Change Advisory Board (CAB).
4. **Deployment:** Pushing patches during scheduled maintenance windows.
5. **Auditing & Verification:** Scanning production endpoints to verify successful installation.
"""

    notes["04 - Domain 4 - Security Operations/4.2 - Asset Management (Hardware, Software, Data).md"] = """# 4.2 Asset Management (Hardware, Software, Data)

## Asset Management Foundations
"You cannot protect what you do not know you own."

### 1. Hardware Asset Management
- Automated network discovery (network scanners, SNMP sweeps, 802.1X device profiling).
- Asset tagging (RFID tags, barcoding, physical inventory audits).
- Tracking asset lifecycle: Acquisition ➔ Deployment ➔ Maintenance ➔ Decommissioning/Sanitization.

### 2. Software Asset Management
- Maintaining software inventory and authorized application lists.
- License compliance monitoring to avoid legal penalties and unsupported expired software.
- Tracking end-of-life (EOL) and end-of-support (EOS) software versions.

### 3. Data Asset Classification
- Cataloging sensitive data across cloud repositories, file servers, and databases.
- Tagging data according to enterprise sensitivity classifications.
"""

    notes["04 - Domain 4 - Security Operations/4.3 - Vulnerability Management & Penetration Testing.md"] = """# 4.3 Vulnerability Management & Penetration Testing

## 1. Vulnerability Scanning
- **Credentialed Scan (Authenticated):** Scanner is provided valid administrative login credentials. Examines internal file systems, registry keys, software versions, and local configs. Low false positives.
- **Non-Credentialed Scan (Unauthenticated):** Scanner tests external network interfaces from an outsider perspective. Detects open ports and exposed services; cannot inspect internal system files.
- **CVSS (Common Vulnerability Scoring System):**
  - Scores range from **0.0 to 10.0** (Low: 0.1-3.9, Medium: 4.0-6.9, High: 7.0-8.9, Critical: 9.0-10.0).

---

## 2. Penetration Testing (Ethical Hacking)

```
[ Reconnaissance (Passive/Active) ]
                │
                ▼
      [ Vulnerability Scanning ]
                │
                ▼
     [ Initial Exploitation ]
                │
                ▼
  [ Privilege Escalation & Lateral Movement ]
                │
                ▼
     [ Persistence & Exfiltration ]
                │
                ▼
      [ Reporting & Remediation ]
```

### Testing Methodologies:
- **Black Box:** Pen tester has zero prior knowledge of the target environment (simulates external hacker).
- **White Box:** Pen tester has complete internal documentation, architectural diagrams, source code, and credentials.
- **Gray Box:** Pen tester has limited knowledge (e.g., standard employee login credentials).

### Pen Testing Teams:
- **Red Team:** Offense; simulates real-world adversary tactics, techniques, and procedures (TTPs).
- **Blue Team:** Defense; security analysts monitoring SIEM, blocking intrusions, and hardening systems.
- **Purple Team:** Collaborative integration where Red and Blue teams share real-time feedback to optimize defenses.
- **White Team:** Exercise controllers and referees who establish rules of engagement (RoE).
"""

    notes["04 - Domain 4 - Security Operations/4.4 - Modifying Enterprise Security Capabilities.md"] = """# 4.4 Modifying Enterprise Security Capabilities

## 1. Email Security Gateway Protocols

```
┌─────────────────────────────────────────────────────────────────┐
│                      The Email Security Trio                    │
├─────────┬──────────────────┬────────────────────────────────────┤
│ Protocol│ Record Type      │ Security Function                  │
├─────────┼──────────────────┼────────────────────────────────────┤
│ SPF     │ DNS TXT Record   │ Specifies IP addresses permitted   │
│         │                  │ to send email for the domain.      │
├─────────┼──────────────────┼────────────────────────────────────┤
│ DKIM    │ DNS TXT (Public) │ Cryptographically signs outgoing   │
│         │ + Private Key    │ email to guarantee message integrity│
├─────────┼──────────────────┼────────────────────────────────────┤
│ DMARC   │ DNS TXT Record   │ Defines policy (none, quarantine,  │
│         │                  │ reject) if SPF or DKIM fails.      │
└─────────┴──────────────────┴────────────────────────────────────┘
```

---

## 2. SIEM & SOAR
- **SIEM (Security Information and Event Management):**
  - Aggregates, normalizes, and correlates log data across thousands of network endpoints, servers, and security appliances in real time to generate security alerts.
- **SOAR (Security Orchestration, Automation, and Response):**
  - Integrates diverse security tools into automated **Playbooks** and **Runbooks** to execute automated incident response actions (e.g., automatically isolating a host or revoking credentials upon malware detection) without human delay.
"""

    notes["04 - Domain 4 - Security Operations/4.5 - Identity and Access Management (IAM) & Federation.md"] = """# 4.5 Identity and Access Management (IAM) & Federation

## 1. Authentication Protocols & Ports

| Protocol | Port / Transport | Defining Characteristics |
| :--- | :--- | :--- |
| **Kerberos** | **TCP/UDP 88** | Ticket-based SSO protocol used in Windows Active Directory. Utilizes a **Key Distribution Center (KDC)**, **Ticket Granting Ticket (TGT)**, and symmetric session keys. Prevents replay attacks via timestamps (requires NTP time sync within 5 minutes). |
| **RADIUS** | **UDP 1812 (Auth), UDP 1813 (Acct)** | Centralized AAA standard. **Encrypts only the password packet**; leaves username and attributes in cleartext. Combines authentication and authorization. |
| **TACACS+** | **TCP 49** | Cisco proprietary AAA protocol. **Separates Authentication, Authorization, and Accounting** into distinct functions. **Encrypts the entire payload** (confidentiality). |
| **LDAP / LDAPS** | **TCP 389 / TCP 636** | Lightweight Directory Access Protocol. LDAPS encapsulates LDAP over TLS. |

---

## 2. Federation & Web Single Sign-On (SSO)
- **SAML 2.0 (Security Assertion Markup Language):** XML-based framework used for web browser SSO between an **Identity Provider (IdP)** and a **Service Provider (SP)**.
- **OAuth 2.0:** Framework designed specifically for **Authorization** (granting an application scoped access to user data via bearer access tokens).
- **OpenID Connect (OIDC):** Identity authentication layer built on top of OAuth 2.0; issues JSON Web Tokens (**JWT**) for **Authentication**.

---

## 3. 802.1X & EAP Framework
- **802.1X:** Port-based network access control standard. Involves three roles:
  1. **Supplicant:** The client device requesting network admission.
  2. **Authenticator:** The network switch or wireless access point.
  3. **Authentication Server:** Central RADIUS server validating credentials.
- **EAP Types:**
  - **EAP-TLS:** Mutual authentication; requires X.509 digital certificates on **both client and server**. Highest security.
  - **PEAP (Protected EAP):** Server requires a certificate; client authenticates inside an encrypted TLS tunnel using MS-CHAPv2 password.
  - **EAP-TTLS:** Server requires a certificate; client can use various tunneled authentication methods.

---

## 4. Multi-Factor Authentication (MFA)
MFA requires **two or more distinct authentication categories**:
1. **Something You Know:** Password, PIN, passphrase.
2. **Something You Have:** Smartcard, hardware token (YubiKey), smartphone authenticator app (TOTP/HOTP).
3. **Something You Are:** Fingerprint, iris/retina scan, facial geometry (Biometrics).
4. **Somewhere You Are:** GPS location, IP geofencing.
5. **Something You Do:** Keystroke dynamics, handwriting signature speed.

> [!WARNING] Exam Trap
> Entering a password and a PIN is **NOT** MFA! Both are "Something You Know" (Single-factor authentication with two credentials).

---

## 5. Access Control Models
- **DAC (Discretionary Access Control):** The creator/owner of a file determines who has read/write permissions (standard Windows NTFS file sharing).
- **MAC (Mandatory Access Control):** Permissions are dictated by the operating system based on fixed security classification labels (e.g., Top Secret, Secret, Confidential) matched against user clearance levels. Non-discretionary.
- **RBAC (Role-Based Access Control):** Permissions are assigned to specific job roles or groups (e.g., "Network Admin", "HR Specialist"); users inherit permissions based on job function.
- **ABAC (Attribute-Based Access Control):** Dynamic, granular model evaluating boolean policies based on attributes of the *subject*, *resource*, *action*, and *environment* (e.g., allow doctor to view patient record ONLY if location is inside hospital AND time is during shift).
"""

    notes["04 - Domain 4 - Security Operations/4.6 - Automation, Orchestration & Secure DevOps.md"] = """# 4.6 Automation, Orchestration & Secure DevOps

## 1. Automation in Security Operations
- **Playbooks:** High-level strategic plans outlining organizational incident response policies and workflows.
- **Runbooks:** Detailed, step-by-step procedural guides and automated scripts executing specific operational actions (e.g., querying VirusTotal, blocking an IP on a firewall, revoking a token).

---

## 2. DevSecOps & Secure CI/CD Pipelines
Integrating security testing continuously throughout the software development life cycle (SDLC):

```
[ Code ] ➔ [ Build ] ➔ [ Test ] ➔ [ Release ] ➔ [ Deploy ] ➔ [ Monitor ]
   │           │          │
   ▼           ▼          ▼
 [ SAST ]   [ SCA ]    [ DAST ]
```

- **SAST (Static Application Security Testing):** "White-box" testing that analyzes source code, byte code, or binaries for security vulnerabilities *without executing the program*.
- **DAST (Dynamic Application Security Testing):** "Black-box" testing that evaluates running applications from the outside to discover runtime and environment vulnerabilities (e.g., SQLi, XSS).
- **SCA (Software Composition Analysis):** Scans open-source third-party dependencies and libraries for known Common Vulnerabilities and Exposures (CVEs) and licensing risks.
"""

    notes["04 - Domain 4 - Security Operations/4.7 - Forensic Investigation, Logging & Data Sources.md"] = """# 4.7 Forensic Investigation, Logging & Data Sources

## 1. The Order of Volatility (RFC 3227)
When acquiring forensic evidence from a compromised system, gather data in order from **most volatile to least volatile** to prevent evidence destruction:

```
1. CPU Registers and CPU Cache (Disappears in nanoseconds)
2. Routing Table, ARP Cache, Process Table, Kernel Stats, Memory (RAM)
3. Temporary File Systems / Swap Space / Paging Files
4. Hard Disk, Solid State Drives, Flash Storage
5. Remote Logging and Monitoring Data
6. Physical Configuration and Network Topology
7. Archival Media, Tapes, Optical Backups
```

---

## 2. Forensic Principles & Procedures
- **Chain of Custody:** Detailed chronological documentation recording the collection, transfer, custody, analysis, and disposition of physical and electronic evidence.
- **Legal Hold:** A formal directive requiring an organization to preserve all relevant paper and electronic records when litigation is anticipated.
- **Hardware Write-Blocker:** Physical hardware device intercepting commands between forensic workstation and suspect drive, allowing read commands while strictly blocking any write modifications.
- **Bit-Stream Forensic Image (Bit-by-Bit):** An exact physical duplicate of storage media capturing slack space, unallocated clusters, and deleted files.
- **Cryptographic Hash Verification:** Computing cryptographic hashes (SHA-256) of the original drive and the forensic clone; the hashes must match identically to be admissible in court.
"""

    notes["04 - Domain 4 - Security Operations/4.8 - Incident Response Procedures & Lifecycle.md"] = """# 4.8 Incident Response Procedures & Lifecycle

## Incident Response Lifecycle (NIST SP 800-61 / CompTIA)

```
┌──────────────────────────────────────────────────────────┐
│ 1. Preparation                                           │
│ Policies, tools, IR team (CSIRT) training, playbooks     │
└────────────────────────────┬─────────────────────────────┘
                             ▼
┌──────────────────────────────────────────────────────────┐
│ 2. Detection & Analysis                                  │
│ SIEM alerts, triage, scope determination, IOC validation │
└────────────────────────────┬─────────────────────────────┘
                             ▼
┌──────────────────────────────────────────────────────────┐
│ 3. Containment                                           │
│ Isolation of hosts, sandboxing, network segmentation     │
└────────────────────────────┬─────────────────────────────┘
                             ▼
┌──────────────────────────────────────────────────────────┐
│ 4. Eradication & Recovery                                │
│ Malware removal, wiping, rebuilding, restoring backups   │
└────────────────────────────┬─────────────────────────────┘
                             ▼
┌──────────────────────────────────────────────────────────┐
│ 5. Post-Incident Activity (Lessons Learned)              │
│ Root-cause analysis, documentation, process improvement  │
└──────────────────────────────────────────────────────────┘
```

### Containment Strategies:
- **Isolation:** Disconnecting infected endpoints from the network (physically unplugging ethernet or placing on quarantined VLAN) while keeping machine powered on to preserve RAM for forensics.
- **Segmentation:** Blocking routing between infected subnets and critical core enterprise segments.
- **Sandboxing:** Executing suspicious binaries in an isolated virtualization sandbox to observe behavior.
"""

    notes["04 - Domain 4 - Security Operations/4.9 - Personnel Security & Security Awareness.md"] = """# 4.9 Personnel Security & Security Awareness

## 1. Administrative Personnel Controls
- **Separation of Duties:** Splitting critical business tasks among multiple employees to prevent fraud and abuse (e.g., one person requests purchase, another approves payment).
- **Dual Control:** Requiring two people to execute a single sensitive action simultaneously (e.g., launching nuclear weapons, opening safety vaults, signing root certificates).
- **Mandatory Vacations:** Forcing employees in high-risk financial roles to take consecutive vacation time while another employee takes over their duties, exposing hidden fraud or embezzlement.
- **Job Rotation:** Cross-training and rotating employee responsibilities periodically to detect irregularities and prevent single points of failure.
- **Least Privilege:** Users receive only the minimum permissions necessary to perform their job duties.

---

## 2. Personnel Policies
- **Acceptable Use Policy (AUP):** Clear rules governing appropriate employee use of organizational computers, internet access, and mobile devices.
- **Clean Desk Policy:** Mandating that all sensitive documents, tokens, and storage media be locked away when workstations are unattended.
- **Onboarding & Offboarding:**
  - *Offboarding:* Immediate revocation of all physical and logical access credentials, return of company equipment, exit interview.
- **Security Awareness Training:** Phishing simulation campaigns, social engineering defense, and role-based training.
"""

    return notes


def get_domain4_flashcards():
    cards = [
        # 4.1 Hardening & Baselines
        (
            "What is the primary difference between EDR and traditional signature-based antivirus?",
            "Traditional antivirus relies on known file signatures to block malware.<br><br><b>EDR (Endpoint Detection and Response)</b> continuously records endpoint activity, analyzes behavioral anomalies in memory and process trees in real time, and provides automated containment capabilities.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.1 EndpointSecurity"
        ),
        (
            "What are CIS Benchmarks?",
            "Prescriptive, consensus-based security configuration guides published by the Center for Internet Security to harden operating systems, web servers, databases, and network devices.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.1 Hardening"
        ),
        # 4.3 Vulnerability Management & Pen Testing
        (
            "How does a Credentialed vulnerability scan differ from a Non-Credentialed scan?",
            "<b>Credentialed:</b> The scanner logs into the host with admin rights; inspects internal registry keys, patch levels, and installed files with minimal network overhead and low false positives.<br><br><b>Non-Credentialed:</b> Scans externally from the network; identifies only exposed open ports and unauthenticated banners.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.3 VulnerabilityManagement"
        ),
        (
            "Compare Black Box, White Box, and Gray Box penetration tests.",
            "<b>Black Box:</b> Tester has zero prior knowledge of the target environment.<br><b>White Box:</b> Tester has full access to source code, network diagrams, and credentials.<br><b>Gray Box:</b> Tester has partial knowledge (e.g., standard user credentials).",
            "SY0-701 SY0-701::Domain4 SY0-701::4.3 PenetrationTesting"
        ),
        (
            "What is the role of a Purple Team in cybersecurity exercises?",
            "A collaborative unit where the <b>Red Team (attackers) and Blue Team (defenders) work together in real time</b> to test controls and immediately optimize detection rules.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.3 PenetrationTesting"
        ),
        # 4.4 Modifying Security Capabilities
        (
            "Explain the functions of SPF, DKIM, and DMARC in email security.",
            "1. <b>SPF:</b> DNS TXT record listing authorized sending mail server IP addresses.<br>2. <b>DKIM:</b> Signs outbound emails with a private key; recipient verifies with public key in DNS.<br>3. <b>DMARC:</b> Directs recipient mail servers how to treat messages (none, quarantine, reject) failing SPF or DKIM.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.4 MailSecurity"
        ),
        (
            "What is the primary operational difference between SIEM and SOAR?",
            "<b>SIEM:</b> Aggregates, normalizes, and correlates log data to generate alerts.<br><br><b>SOAR:</b> Takes SIEM alerts and executes <b>automated incident response workflows (playbooks)</b> to mitigate threats without manual intervention.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.4 SecOps"
        ),
        # 4.5 IAM & Federation
        (
            "What protocol uses TCP port 88 and relies on a Key Distribution Center (KDC) and Ticket Granting Tickets (TGT)?",
            "<b>Kerberos</b>.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 Protocols"
        ),
        (
            "Compare RADIUS and TACACS+ regarding transport protocols and encryption.",
            "<b>RADIUS:</b> Uses <b>UDP (ports 1812/1813)</b>; encrypts <i>only the password</i>; combines authentication and authorization.<br><br><b>TACACS+:</b> Uses <b>TCP (port 49)</b>; encrypts the <i>entire packet payload</i>; separates Authentication, Authorization, and Accounting.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 Protocols"
        ),
        (
            "What are the three components of the 802.1X port-based network authentication standard?",
            "1. <b>Supplicant:</b> Client device requesting network access.<br>2. <b>Authenticator:</b> Network switch or wireless AP enforcing port access.<br>3. <b>Authentication Server:</b> Central RADIUS server validating credentials.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 802.1X"
        ),
        (
            "Which EAP method provides the highest security by requiring digital certificates on both the server and the client?",
            "<b>EAP-TLS</b> (Extensible Authentication Protocol - Transport Layer Security).",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 802.1X"
        ),
        (
            "Differentiate SAML, OAuth 2.0, and OpenID Connect (OIDC).",
            "<b>SAML:</b> XML-based web SSO for enterprise identity federation.<br><b>OAuth 2.0:</b> Token-based framework designed strictly for <b>Authorization</b> (delegated access).<br><b>OpenID Connect (OIDC):</b> Identity layer on top of OAuth 2.0 providing <b>Authentication</b> via JWT tokens.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 Federation"
        ),
        (
            "Why is entering a password followed by a PIN NOT considered Multi-Factor Authentication (MFA)?",
            "Because both a password and a PIN belong to the <b>exact same category: 'Something You Know'</b>. MFA strictly requires credentials from two or more <i>different</i> categories (e.g., Knowledge + Possession).",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 MFA"
        ),
        (
            "Compare DAC, MAC, RBAC, and ABAC access control models.",
            "<b>DAC (Discretionary):</b> Owner controls permissions.<br><b>MAC (Mandatory):</b> OS enforces access based on security clearance labels (Top Secret/Secret).<br><b>RBAC (Role-Based):</b> Access tied to job roles/groups.<br><b>ABAC (Attribute-Based):</b> Granular access evaluated dynamically against user, resource, and environmental attributes.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 AccessControl"
        ),
        # 4.6 DevSecOps
        (
            "What is the difference between SAST and DAST in application security testing?",
            "<b>SAST (Static Application Security Testing):</b> White-box testing analyzing source code *at rest* before compilation.<br><br><b>DAST (Dynamic Application Security Testing):</b> Black-box testing testing the application *while running* from an external attacker perspective.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.6 DevSecOps"
        ),
        # 4.7 Forensics & Volatility
        (
            "List the Order of Volatility from most volatile to least volatile according to RFC 3227.",
            "1. <b>CPU Registers & Cache</b><br>2. <b>RAM, Routing Tables, ARP Cache, Process Table</b><br>3. <b>Temporary File Systems / Swap / Paging file</b><br>4. <b>Hard Disk / SSD / Storage Media</b><br>5. <b>Remote Logs & Network Monitoring</b><br>6. <b>Physical Configuration & Topology</b><br>7. <b>Archival & Backup Media</b>",
            "SY0-701 SY0-701::Domain4 SY0-701::4.7 Forensics"
        ),
        (
            "What is a Hardware Write-Blocker and why is it used in digital forensics?",
            "A physical hardware adapter connecting a suspect drive to a forensic workstation that allows reading data while physically preventing any write modifications, preserving original evidence integrity.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.7 Forensics"
        ),
        (
            "What is Chain of Custody in digital forensics?",
            "A comprehensive legal document proving who collected evidence, when it was handled, how it was stored, who transferred it, and that its integrity remained intact using matching cryptographic hashes.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.7 Forensics"
        ),
        # 4.8 Incident Response
        (
            "What are the five phases of the Incident Response lifecycle (CompTIA / NIST SP 800-61)?",
            "1. <b>Preparation</b><br>2. <b>Detection & Analysis</b><br>3. <b>Containment</b><br>4. <b>Eradication & Recovery</b><br>5. <b>Post-Incident Activity (Lessons Learned)</b>",
            "SY0-701 SY0-701::Domain4 SY0-701::4.8 IncidentResponse"
        ),
        # 4.9 Personnel Security
        (
            "How does Mandatory Vacation policy uncover internal corporate fraud or embezzlement?",
            "When an employee is forced to step away from their duties for an extended consecutive period, another employee must take over their accounts and duties, exposing fraudulent reconciliations or illicit transactions.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.9 PersonnelSecurity"
        ),
        (
            "What is the difference between Separation of Duties and Dual Control?",
            "<b>Separation of Duties:</b> Dividing steps of a critical business process among different people so no single individual can complete it alone (e.g., purchasing vs. accounts payable).<br><br><b>Dual Control:</b> Requiring two authorized people to act simultaneously to execute a single sensitive action (e.g., dual keys to open a vault).",
            "SY0-701 SY0-701::Domain4 SY0-701::4.9 PersonnelSecurity"
        ),
        # Domain 4 Extra High-Yield Cards
        (
            "What security improvement does WPA3 introduce over WPA2-Personal?",
            "WPA3 replaces the vulnerable 4-way handshake (Pre-Shared Key) with <b>Simultaneous Authentication of Equals (SAE)</b>, providing forward secrecy and rendering offline dictionary/brute-force attacks impossible even with weak passwords.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 WirelessSecurity"
        ),
        (
            "What is Privileged Access Management (PAM) and Just-in-Time (JIT) access?",
            "<b>PAM:</b> Dedicated tools and policies to secure, manage, and audit administrative accounts (root/domain admin).<br><br><b>JIT Access:</b> Granting elevated admin privileges strictly on-demand for a temporary, limited time window, automatically revoking them when the task is finished.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.5 PAM"
        ),
        (
            "Identify what each of the following common Windows Security Event IDs represents: 4624, 4625, 4720, and 1102.",
            "• <b>4624:</b> Successful account logon.<br>• <b>4625:</b> Failed account logon (indicator of brute-force/password spraying).<br>• <b>4720:</b> New user account created (indicator of persistence).<br>• <b>1102:</b> The audit log was cleared (indicator of attacker anti-forensics).",
            "SY0-701 SY0-701::Domain4 SY0-701::4.7 LogAnalysis"
        ),
        (
            "What is Mobile Device Management (MDM) Containerization?",
            "Separating personal employee data and corporate enterprise applications into isolated, encrypted sandboxes on a mobile device (BYOD), allowing IT to remotely wipe corporate data without touching personal photos or texts.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.1 MobileSecurity"
        ),
        (
            "Why must system clocks be synchronized via NTP (Port 123) across network hosts during incident response and log analysis?",
            "Accurate time synchronization is essential for <b>chronological log correlation</b> across firewalls, proxies, and endpoints to reconstruct attacker timelines, and is required by Kerberos (fails if clock drift > 5 minutes).",
            "SY0-701 SY0-701::Domain4 SY0-701::4.7 LogAnalysis"
        ),
        (
            "What is the difference between a Bit-Stream Disk Image and a standard file copy in digital forensics?",
            "A <b>Bit-Stream Image (physical clone)</b> copies every single bit sequentially, capturing <b>slack space, unallocated clusters, and deleted/hidden files</b>, whereas a file copy only transfers currently visible files.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.7 Forensics"
        ),
        (
            "What is Software Composition Analysis (SCA)?",
            "Automated scanning tool in DevSecOps that inspects open-source libraries and third-party dependencies in application code for known vulnerabilities (CVEs) and software licensing compliance issues.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.6 DevSecOps"
        ),
        (
            "What is the difference between Inherent Risk, Residual Risk, and Secondary Risk?",
            "• <b>Inherent Risk:</b> The raw level of risk present before any security controls or safeguards are applied.<br>• <b>Residual Risk:</b> The remaining risk after security controls are implemented.<br>• <b>Secondary Risk:</b> A new risk introduced as a direct consequence of implementing a security control.",
            "SY0-701 SY0-701::Domain4 SY0-701::4.0 Risk"
        ),

    ]
    return cards

if __name__ == "__main__":
    print(f"Domain 4: {len(get_domain4_notes())} notes, {len(get_domain4_flashcards())} cards")
