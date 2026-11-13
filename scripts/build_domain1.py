import os

def get_domain1_notes():
    notes = {}
    
    notes["01 - Domain 1 - General Security Concepts/1.0 - Domain 1 Overview.md"] = """# Domain 1: General Security Concepts (12% of Examination)

## Overview
Domain 1 establishes the bedrock of cybersecurity principles, frameworks, and foundational methodologies tested on the CompTIA Security+ SY0-701 exam. This domain accounts for **12% of the exam**, translating to approximately 10 to 12 questions.

Professor Messer emphasizes that mastering these concepts early is crucial because every subsequent domain (Threats, Architecture, Operations, and Governance) relies directly on the definitions, controls, and cryptographic mechanisms established here.

---

## Exam Objectives in Domain 1
- [[1.1 - Security Controls & Types|1.1 Compare and contrast various types of security controls]]
- [[1.2 - Fundamental Security Concepts & Zero Trust|1.2 Summarize fundamental security concepts and Zero Trust Architecture]]
- [[1.3 - Change Management & Security Impact|1.3 Explain the importance of change management processes and the impact on security]]
- [[1.4 - Cryptography, PKI & Encryption Solutions|1.4 Explain the importance of using appropriate cryptographic solutions]]

---

## Key Exam Themes & High-Yield Takeaways
1. **Security Control Classification:** Be prepared for scenario questions where you must categorize a control by both its **mechanism** (Technical, Managerial, Operational, Physical) and its **function** (Preventive, Deterrent, Detective, Corrective, Compensating, Directive).
2. **CIA Triad & AAA:** Know which control protects which leg of the CIA triad (e.g., encryption for Confidentiality, hashing/digital signatures for Integrity, redundancy/clustering for Availability).
3. **Zero Trust Principles:** "Never trust, always verify." Understand the separation between the **Control Plane** (Policy Decision Point) and the **Data Plane** (Policy Enforcement Point).
4. **Change Management:** Uncontrolled change is one of the leading causes of security incidents. Understand RFCs, rollback plans, and the CAB's role.
5. **Cryptography & PKI:** Differentiate symmetric vs. asymmetric ciphers, hashing vs. encryption, digital signatures, certificate extensions (.pem, .crt, .pfx), and the purpose of OCSP Stapling and Perfect Forward Secrecy (PFS).

---
> [!TIP] Professor Messer Study Tip
> On the exam, when asked about digital signatures, remember the exact sequence: The sender generates a hash of the message, encrypts the hash with their **private key**, and the recipient verifies it by decrypting the hash with the sender's **public key** and comparing it to their own computed hash. This ensures both **Integrity** and **Non-repudiation**.

---
## Related Flashcard Decks
- [[Anki Decks/Domain_1_General_Security_Concepts.tsv|Domain 1 Anki Flashcard TSV]]
- [[Anki Decks/CompTIA_Security_Plus_SY0-701_Master_Deck.tsv|Full SY0-701 Master Deck]]
"""

    notes["01 - Domain 1 - General Security Concepts/1.1 - Security Controls & Types.md"] = """# 1.1 Security Controls & Types

## Objective Summary
Security controls are safeguards and countermeasures designed to avoid, detect, counteract, or minimize security risks to physical property, information, computer systems, or other assets.

CompTIA SY0-701 classifies security controls along two distinct dimensions:
1. **Control Category** (How the control is implemented)
2. **Control Function / Type** (What goal the control accomplishes)

---

## 1. Control Categories (Implementation Methods)

| Category | Description | Real-World Examples |
| :--- | :--- | :--- |
| **Technical (Logical)** | Implemented through computer systems, hardware devices, or software algorithms. | Firewalls, Intrusion Prevention Systems (IPS), Access Control Lists (ACLs), multi-factor authentication (MFA), encryption, antivirus/EDR. |
| **Managerial (Administrative)** | Strategic mechanisms focused on administrative oversight, risk management, and organizational policies. | Security policies, risk assessments, third-party vendor audits, standard operating procedures (SOPs). |
| **Operational** | Executed by human personnel as part of day-to-day organizational workflows. | Security awareness training, background checks, visitor logging, clean desk audits, incident response drills. |
| **Physical** | Real-world tangible barriers preventing physical access to facilities or hardware. | Fences, mantraps (access control vestibules), bollards, security guards, door badge readers, video surveillance (CCTV). |

---

## 2. Control Functions (Control Goals)

CompTIA and Professor Messer categorize controls based on their operational timing and purpose:

```
                  ┌────────────────────────────────────────┐
                  │          Security Controls             │
                  └──────────────────┬─────────────────────┘
         ┌───────────────────────────┼───────────────────────────┐
         ▼                           ▼                           ▼
  [ Preventive ]               [ Detective ]               [ Corrective ]
Stop incident before it      Identify incident in        Restore systems after
occurs (Firewall, Locks)     progress/past (Logs, IDS)   incident (Backups, Patch)
         │                           │                           │
         ▼                           ▼                           ▼
  [ Deterrent ]               [ Compensating ]             [ Directive ]
Discourage attacker          Alternative safeguard       Mandate compliance
(Warning signs, Guard dog)   (Air-gap legacy machine)    (AUP, Mandatory leave)
```

### Detailed Breakdown:
- **Preventive:** Designed to stop a security incident from occurring in the first place.
  - *Examples:* IPS, firewalls, least privilege policies, security fences, biometric door locks.
- **Deterrent:** Discourages bad actors from attempting an attack by signaling that consequences exist.
  - *Examples:* "Authorized Personnel Only" signs, visible security cameras, security guards at entrances.
- **Detective:** Identifies and alerts on security violations or anomalous activity during or after an incident.
  - *Examples:* Motion detectors, audit logs, IDS, SIEM alerts, file integrity monitoring (FIM).
- **Corrective:** Reverses the impact of an incident and restores normal operational status.
  - *Examples:* Restoring backups after ransomware, terminating a compromised process, patch deployment.
- **Compensating:** An alternative control used when a primary security control cannot be implemented (often due to legacy equipment or budget limits).
  - *Examples:* Placing an unpatchable legacy industrial machine on an isolated VLAN with strict network monitoring instead of upgrading the OS.
- **Directive:** Prescribes required actions or rules through explicit mandates or policies.
  - *Examples:* Acceptable Use Policy (AUP), mandatory password rotation policy.

---

## Professor Messer Exam Tips: Combining Categories and Functions
Questions frequently combine category and function:
- A **firewall** is a *Technical Preventive* control.
- An **audit log review** is an *Operational Detective* control.
- A **security guard checking badges** is an *Operational / Physical Preventive & Deterrent* control.
- A **backup restoration procedure** is an *Operational / Technical Corrective* control.
"""

    notes["01 - Domain 1 - General Security Concepts/1.2 - Fundamental Security Concepts & Zero Trust.md"] = """# 1.2 Fundamental Security Concepts & Zero Trust

## 1. The CIA Triad
The core model for information security:

```
                      [ Confidentiality ]
                             /   \\
                            /     \\
                           /       \\
             [ Integrity ] --------- [ Availability ]
```

- **Confidentiality:** Ensuring data is accessible only to authorized individuals, entities, or processes.
  - *Controls:* Symmetric/Asymmetric encryption, access control lists (ACLs), file permissions, data classification, tokenization.
- **Integrity:** Ensuring data has not been altered, tampered with, or corrupted in an unauthorized manner.
  - *Controls:* Hashing (SHA-256), digital signatures, Message Authentication Codes (HMAC), File Integrity Monitoring (FIM).
- **Availability:** Ensuring systems, networks, and data are accessible and operational when authorized users need them.
  - *Controls:* Redundant hardware (RAID, UPS), clustering, load balancers, regular data backups, disaster recovery sites.

---

## 2. Non-Repudiation
- **Definition:** The assurance that an entity cannot deny the authenticity of their signature on a document or the sending of a message that they originated.
- **Implementation:** Achieved through **Asymmetric Cryptography** (Digital Signatures) combined with timestamping and audit logging.
- *Key Takeaway:* Hashing alone does NOT provide non-repudiation (anyone with the same data can compute the hash). Non-repudiation requires the sender's **private key**.

---

## 3. The AAA Framework
- **Authentication:** Verifying the claimed identity of a user or device (e.g., verifying a password, fingerprint, or token).
- **Authorization:** Determining what permissions, resources, and actions an authenticated user is permitted to perform (e.g., RBAC, read/write permissions).
- **Accounting:** Tracking and recording user activities, resource access, and timestamps for audits and forensics (e.g., syslog, radius accounting).

---

## 4. Zero Trust Architecture (ZTA)
Zero Trust is a strategic cybersecurity framework based on the principle: **"Never trust, always verify."**

### Core Tenets of Zero Trust:
1. **Assume Breach:** Treat every network (internal or external) as hostile. Internal LAN traffic is no longer implicitly trusted.
2. **Verify Explicitly:** Always authenticate and authorize based on all available data points (identity, device health, location, data classification).
3. **Least Privilege Access:** Grant access strictly on a just-in-time (JIT) and just-enough-access (JEA) basis.
4. **Microsegmentation:** Dividing the network into small, isolated security zones to prevent lateral movement of attackers.

### Architectural Planes:
- **Control Plane:** Governs policy decisions and orchestration.
  - **Policy Decision Point (PDP):** Evaluates user credentials, context, and system posture to grant or deny access.
- **Data Plane:** Carries actual application traffic.
  - **Policy Enforcement Point (PEP):** Intercepts network requests and strictly enforces decisions made by the PDP.

---

## 5. Physical Security Controls
- **Bollards:** Physical barriers preventing vehicle ramming attacks.
- **Access Control Vestibules (Mantraps):** Two-door interlocking systems preventing **tailgating** and **piggybacking**.
- **Biometric Systems:** Retina, iris, fingerprint, or facial recognition.
- **Air Gap:** Physically isolating a computer or network from any external network or internet connection (used in SCADA/classified environments).
- **Faraday Cage:** An enclosure used to block electromagnetic fields, preventing wireless eavesdropping or signal emission.

---

## 6. Deception & Disruption Technologies
- **Honeypot:** A decoy system designed to lure attackers, detect their tactics, and analyze tools without putting production systems at risk.
- **Honeynet:** A network containing multiple honeypots simulating an enterprise network segment.
- **Honeyfile / Honeytoken:** Decoy files or fake database credentials that trigger alerts immediately when accessed.
- **DNS Sinkholing:** Redirecting malicious domain traffic (e.g., botnet C2 traffic) to an administrative-controlled IP address for analysis or blocking.
"""

    notes["01 - Domain 1 - General Security Concepts/1.3 - Change Management & Security Impact.md"] = """# 1.3 Change Management & Security Impact

## Overview
Change management is the structured approach to transitioning individuals, teams, and organizations from a current state to a desired future state. In cybersecurity, uncontrolled changes are among the top causes of unplanned outages, configuration drift, and introduced vulnerabilities.

---

## Key Components of the Change Management Process

```
[ Request for Change (RFC) ]
              │
              ▼
    [ Impact Analysis ]
              │
              ▼
   [ Rollback / Backout Plan ]
              │
              ▼
[ Change Advisory Board (CAB) Review & Approval ]
              │
              ▼
[ Testing & Sandbox Validation ]
              │
              ▼
 [ Implementation & Monitoring ]
              │
              ▼
    [ Post-Change Review ]
```

### 1. Request for Change (RFC)
A formal document submitted by a team or administrator detailing:
- The exact change to be made.
- The business justification and urgency.
- Affected systems, users, and networks.
- Proposed implementation schedule (maintenance window).

### 2. Impact Analysis
Assessing risks associated with the proposed change:
- Security posture impact (Does this open ports or modify firewall policies?).
- Availability impact (Will business operations experience downtime?).
- Dependency mapping (Which other services depend on this system?).

### 3. Rollback (Backout) Plan
- **Mandatory requirement:** Every RFC must include detailed instructions on how to quickly and safely revert the system to its pre-change state if the implementation fails.

### 4. Change Advisory Board (CAB)
- A cross-functional committee (representatives from IT, security, legal, executive management) responsible for evaluating, prioritizing, and authorizing significant changes.
- In emergencies, an **Emergency CAB (ECAB)** convenes for expedited approvals (e.g., critical zero-day patching).

### 5. Testing & Validation
- Testing changes in a non-production staging or sandbox environment before deploying to production.

### 6. Documentation & Version Control
- Updating asset inventory, network diagrams, and configuration baselines.
- Version control ensures traceability and tracking of who made what change and when.
"""

    notes["01 - Domain 1 - General Security Concepts/1.4 - Cryptography, PKI & Encryption Solutions.md"] = """# 1.4 Cryptography, PKI & Encryption Solutions

## 1. Symmetric vs. Asymmetric Encryption

| Feature | Symmetric Encryption | Asymmetric Encryption |
| :--- | :--- | :--- |
| **Key Usage** | Single shared secret key for both encryption and decryption. | Key pair: Public key (encrypt/verify) and Private key (decrypt/sign). |
| **Speed** | Extremely fast; computationally lightweight. | Computationally intensive; slow for large data payloads. |
| **Primary Use Cases** | Bulk data encryption (data at rest, full disk, file encryption, TLS session traffic). | Key exchange, digital signatures, identity verification. |
| **Common Algorithms** | **AES** (128/192/256-bit), **3DES**, **Blowfish**, **Twofish**, **ChaCha20**. | **RSA** (2048-4096 bit), **ECC** (Elliptic Curve Cryptography), **Diffie-Hellman (DH)**. |

---

## 2. Cryptographic Hashing
- **Purpose:** Mathematical one-way function that produces a fixed-length string (digest) from input data of any size. Guarantees **Integrity**.
- **Key Characteristics:** Fixed digest size, deterministic, irreversible, collision-resistant, avalanche effect (small input change causes dramatic digest change).
- **Algorithms:**
  - **MD5:** 128-bit digest. *Deprecated* due to collision vulnerabilities.
  - **SHA-1:** 160-bit digest. *Deprecated* for digital signatures.
  - **SHA-2:** Family including SHA-256 (256-bit) and SHA-512 (512-bit). Widely used standard.
  - **SHA-3:** Modern keccak-based sponge construction alternative to SHA-2.
  - **HMAC (Hash-based Message Authentication Code):** Combines a cryptographic hash function with a secret key. Provides both **Integrity** and **Data Origin Authentication**.

---

## 3. Public Key Infrastructure (PKI)
PKI is the comprehensive system of hardware, software, policies, and procedures needed to create, manage, distribute, use, store, and revoke digital certificates.

```
       [ Certificate Authority (CA) ]
                  │
      Issues & Signs Certificates
                  │
                  ▼
     [ Registration Authority (RA) ] ◄── Validates identity of requester
                  │
                  ▼
         [ Subject / User ]
```

### Key PKI Components:
- **Certificate Authority (CA):** The trusted third party that issues, signs, and manages digital certificates.
- **Registration Authority (RA):** Verifies the identity of certificate applicants before requesting the CA to issue the certificate.
- **Certificate Revocation List (CRL):** A periodically published list of revoked, untrusted certificates.
  - *Drawback:* May have latency between revocation and publication.
- **OCSP (Online Certificate Status Protocol):** A real-time protocol querying the CA to check certificate revocation status.
  - *OCSP Stapling:* The web server queries the OCSP responder directly at regular intervals and "staples" the time-stamped CA response to the SSL/TLS handshake. Reduces CA server load and protects client privacy.

---

## 4. Digital Certificates (X.509)
### Common Certificate Formats:
- **PEM (.pem, .crt, .cer):** Base64 ASCII text format. Starts with `-----BEGIN CERTIFICATE-----`. Very common on Linux/Apache.
- **DER (.der):** Binary format for certificates. Common in Java environments.
- **PKCS#12 (.pfx, .p12):** Password-protected binary format that holds **both the public certificate and the private key**. Used for server migrations and backups.
- **PKCS#7 (.p7b):** Cryptographic message syntax; contains public certificates and chain, but **never includes the private key**.

### Certificate Types:
- **Wildcard Certificate (`*.domain.com`):** Secures the base domain and all first-level subdomains.
- **Subject Alternative Name (SAN):** Allows a single certificate to secure multiple distinct domain names (e.g., `company.com`, `company.org`, `mail.company.com`).
- **Self-Signed Certificate:** Signed by the same entity it certifies; lacks trusted root authority validation (suitable for internal dev/testing).

---

## 5. Key Exchange & Perfect Forward Secrecy (PFS)
- **Diffie-Hellman (DH):** An asymmetric algorithm allowing two parties to securely establish a shared secret key over an insecure channel.
- **Ephemeral Keys (DHE / ECDHE):** Keys generated for each session and discarded immediately after.
- **Perfect Forward Secrecy (PFS):** A cryptographic property ensuring that the compromise of a long-term private key will **not** compromise past session communications.
"""

    return notes


def get_domain1_flashcards():
    cards = [
        # 1.1 Security Controls & Exam Strategy (Day 01)
        (
            "What are the 4 CATEGORIES of security controls, and what is the memory mnemonic?",
            "<b>T-O-M-P</b>:<br>• <b>Technical (Logical):</b> Enforced by hardware/software (firewalls, encryption, ACLs).<br>• <b>Operational:</b> Human day-to-day procedures (awareness training, visitor logs).<br>• <b>Managerial (Administrative):</b> Governance, policies, risk assessments.<br>• <b>Physical:</b> Tangible barriers (fences, bollards, locks).<br><br>💡 <i>Mnemonic: '<b>T</b>ech, <b>O</b>ps, <b>M</b>anagement, <b>P</b>hysical'</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "Match the 6 security control FUNCTIONS to their core operational goals:",
            "• <b>Preventive:</b> Stops an incident <i>before</i> it occurs (firewall, door lock).<br>• <b>Deterrent:</b> Psychologically discourages attackers (warning sign, guard).<br>• <b>Detective:</b> Identifies incidents <i>in progress/after</i> (audit logs, IDS).<br>• <b>Corrective:</b> Reverses damage and restores systems (backups, patch).<br>• <b>Compensating:</b> Alternative workaround for legacy/unpatchable systems.<br>• <b>Directive:</b> Prescribes required behavior via policy (AUP, mandatory leave).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the key difference between a Preventive control and a Deterrent control?",
            "• <b>Preventive:</b> <i>Actively blocks</i> the action (e.g., locked door, firewall).<br>• <b>Deterrent:</b> Only <i>psychologically discourages</i> by signaling consequences (e.g., 'Warning: Security Cameras' sign, visible guard).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "An unpatchable legacy industrial machine is isolated on a dedicated VLAN with strict monitoring. What functional control type is this?",
            "<b>Compensating Control</b><br><br>💡 <i>Key Trigger: An alternative safeguard deployed when the primary control cannot be implemented due to legacy limitations.</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What type of control function is restoring a database snapshot from a backup after a ransomware attack?",
            "<b>Corrective Control</b><br><br>💡 <i>Key Trigger: Mitigates damage and restores systems back to normal operations after an incident.</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "On the CompTIA Security+ SY0-701 exam, what is the recommended strategy for PBQs and unanswered questions?",
            "• <b>PBQs:</b> <b>Flag and skip them immediately</b>; do multiple-choice first to build momentum, then return to PBQs with 30-40 mins left.<br>• <b>Unanswered Questions:</b> <b>Never leave any blank!</b> There is <i>no negative marking</i> for wrong answers.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 ExamStrategy"
        ),
        # 1.2 Fundamental Security Concepts (Day 01)
        (
            "What is the primary goal and #1 safeguard for each pillar of the CIA Triad?",
            "• <b>Confidentiality:</b> Prevent unauthorized viewing ➔ <b>Encryption (AES, TLS)</b>.<br>• <b>Integrity:</b> Prevent unauthorized modification ➔ <b>Hashing (SHA-256) & FIM</b>.<br>• <b>Availability:</b> Prevent outages/downtime ➔ <b>Redundancy (RAID, UPS, Backups)</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is File Integrity Monitoring (FIM), and which CIA Triad pillar does it protect?",
            "<b>File Integrity Monitoring (FIM)</b><br>Protects: <b>Integrity</b><br><br>• Continuously hashes critical OS files (`/etc/passwd`, `system32`) to alert on tampering or malware injection.<br>• <i>Examples:</i> Tripwire, OSSEC.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "Under Confidentiality, what is the difference between Encryption and Steganography?",
            "• <b>Encryption:</b> Scrambles data to make it unreadable (the ciphertext is visible, but cannot be decrypted without the key).<br>• <b>Steganography:</b> <i>Hides the very existence</i> of the secret message inside an innocent carrier file (e.g., text hidden in image pixels).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is Non-Repudiation, and how is it cryptographically achieved?",
            "<b>Non-Repudiation:</b> Assurance that the sender <b>cannot deny</b> originating a message.<br><br>Achieved via <b>Asymmetric Digital Signatures</b>:<br>• <b>Sign:</b> Sender encrypts the message hash with their <b>PRIVATE KEY</b>.<br>• <b>Verify:</b> Recipient decrypts with sender's <b>PUBLIC KEY</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 NonRepudiation"
        ),
        (
            "Why can neither a cryptographic hash nor symmetric encryption alone provide Non-Repudiation?",
            "• <b>Hashing alone:</b> Proves integrity, but <i>anyone</i> can calculate a hash—it does not prove who authored it.<br>• <b>Symmetric encryption:</b> Both sender and receiver share the <i>identical</i> secret key; either person could have authored the ciphertext.<br><br>💡 <i>Only Asymmetric Digital Signatures prove unique identity!</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 NonRepudiation"
        ),
        (
            "What are the 4 steps of the I-AAA identity framework in order?",
            "1. <b>Identification:</b> Claiming who you are (username, badge number).<br>2. <b>Authentication:</b> Proving who you are (password, biometrics).<br>3. <b>Authorization:</b> Deciding what you can access (least privilege, RBAC).<br>4. <b>Accounting:</b> Tracking and logging what you did (audit logs, SIEM).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "What are the 5 recognized factors of authentication?",
            "1. <b>Something You Know:</b> Password, PIN, passphrase.<br>2. <b>Something You Have:</b> Smart card, YubiKey, authenticator app (TOTP).<br>3. <b>Something You Are:</b> Biometrics (fingerprint, facial recognition, iris).<br>4. <b>Somewhere You Are:</b> Geolocation, IP geofencing.<br>5. <b>Something You Do:</b> Behavioral dynamics (typing cadence, gait).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "An app requires a 12-character password AND a 6-digit numeric PIN. Is this Multi-Factor Authentication (MFA)?",
            "<b>NO.</b><br>Both credentials are <i>Something You Know</i> (Single-Factor / Multi-Step).<br><br>💡 <i>Golden MFA Rule: True MFA requires <b>two or more DIFFERENT factor categories</b> (e.g., password [know] + hardware token [have]).</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "What is a security Gap Analysis, and what two states does it evaluate?",
            "Comparing:<br>• <b>Current State:</b> Where your security posture is right now.<br>• <b>Desired Future State:</b> Target benchmark or regulation (NIST CSF 2.0, CIS Controls).<br><br>🎯 <i>Output: A prioritized <b>Remediation Roadmap</b> to close the gaps.</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 GapAnalysis"
        ),
        (
            "What is the foundational philosophy and primary assumption of Zero Trust?",
            "• Philosophy: <b>'Never trust, always verify.'</b><br>• Primary Assumption: <b>Assume breach</b> (treat internal LAN traffic as equally hostile as the open internet; eliminate implicit trust).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In Zero Trust (NIST SP 800-207), what are the roles of the PDP and PEP?",
            "• <b>PDP (Policy Decision Point):</b> Located in the <b>Control Plane</b>; evaluates context/policy and <i>makes the access decision</i>.<br>• <b>PEP (Policy Enforcement Point):</b> Located in the <b>Data Plane</b>; inline gatekeeper that <i>intercepts and enforces</i> the connection.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "What are the two sub-components of the Zero Trust Policy Decision Point (PDP)?",
            "• <b>Policy Engine (PE):</b> The <b>decision brain</b> that evaluates identity, device posture, and risk scores.<br>• <b>Policy Administrator (PA):</b> The <b>control executor</b> that issues commands to the PEP to open or close sessions.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In Zero Trust Architecture, how does East-West traffic differ from North-South traffic?",
            "• <b>North-South:</b> Perimeter traffic entering/exiting the network (Internet ➔ Data Center).<br>• <b>East-West:</b> Lateral traffic moving <i>between servers inside</i> the data center.<br><br>💡 <i>Zero Trust uses <b>Microsegmentation</b> to inspect East-West traffic, stopping lateral movement!</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "What physical security control prevents tailgating or piggybacking into a secure facility?",
            "An <b>Access Control Vestibule</b> (also known as a <b>Mantrap</b>) — a dual-door system where the second door will not open until the first door closes and authentication is verified.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is an Air Gap in security architecture?",
            "A physical and logical separation where a computer or network is completely disconnected from any external networks, including the internet, preventing remote network-based attacks.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is the difference between a Honeypot and a Honeytoken?",
            "<b>Honeypot:</b> A decoy system/server configured to attract attackers and observe their attack methods.<br><br><b>Honeytoken:</b> A decoy piece of data (such as a fake database record, API key, or credential) that has no legitimate business purpose; accessing it triggers an immediate alert.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is DNS Sinkholing?",
            "A technique that supplies a false IP address for known malicious domain names (e.g., malware command-and-control servers), redirecting traffic away from attackers to a controlled destination for logging and analysis.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        # 1.3 Change Management
        (
            "What is a Request for Change (RFC) in change management?",
            "A formal proposal detailing the purpose, scope, impact analysis, risk assessment, schedule, and rollback plan for a planned system or network modification.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is the primary role of the Change Advisory Board (CAB)?",
            "A cross-functional body that reviews, evaluates, prioritizes, and approves or rejects proposed changes to enterprise systems, minimizing disruption and risk.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "Why must every approved RFC include a Rollback (Backout) Plan?",
            "To provide a tested, step-by-step procedure to quickly restore systems to their original stable state if the change fails or causes unexpected outages.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        # 1.4 Cryptography & PKI
        (
            "Compare Symmetric and Asymmetric encryption regarding speed, key management, and use cases.",
            "<b>Symmetric:</b> Uses 1 shared secret key. Extremely fast. Best for bulk data encryption (data at rest, TLS payload). Examples: AES, ChaCha20.<br><br><b>Asymmetric:</b> Uses a public/private key pair. Computationally slower. Solves key exchange problem and provides digital signatures. Examples: RSA, ECC.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the Advanced Encryption Standard (AES) and what key sizes does it support?",
            "A symmetric block cipher with a 128-bit block size that supports key lengths of <b>128, 192, and 256 bits</b>. It is the gold standard for symmetric encryption.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "Why is Elliptic Curve Cryptography (ECC) preferred over RSA on mobile and IoT devices?",
            "ECC provides equivalent cryptographic security to RSA with <b>significantly smaller key sizes</b> (e.g., 256-bit ECC ≈ 3072-bit RSA), consuming vastly less processing power, memory, and battery.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "How does a Digital Signature work to provide both Integrity and Non-Repudiation?",
            "1. Sender hashes the message.<br>2. Sender encrypts the hash with their <b>Private Key</b> (this is the signature).<br>3. Recipient decrypts the hash using the sender's <b>Public Key</b>.<br>4. Recipient hashes the received message and compares the two hashes. If they match: <b>Integrity verified</b> and <b>Non-Repudiation established</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between CRL and OCSP for certificate revocation checks?",
            "<b>CRL (Certificate Revocation List):</b> A static list downloaded periodically from the CA; can become outdated between updates.<br><br><b>OCSP (Online Certificate Status Protocol):</b> An interactive real-time query directly checking the revocation status of an individual certificate.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What problem does OCSP Stapling solve?",
            "Instead of every browser querying the CA directly (causing CA bottlenecks and revealing client browsing history), the <b>web server periodically queries the OCSP responder and 'staples' the signed status response</b> directly into the TLS handshake.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "Which X.509 certificate file format contains both the public certificate and the private key in a password-protected bundle?",
            "<b>PKCS#12 (.pfx or .p12)</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is Perfect Forward Secrecy (PFS)?",
            "A feature of key agreement protocols (using ephemeral Diffie-Hellman like DHE or ECDHE) ensuring that if a server's long-term private key is compromised in the future, past session conversations <b>cannot be decrypted</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        # Domain 1 Extra High-Yield Cards
        (
            "What is the vulnerability associated with Electronic Codebook (ECB) cipher mode?",
            "ECB encrypts identical plaintext blocks into <b>identical ciphertext blocks</b>, preserving patterns and revealing structural information (the infamous 'ECB Penguin'). CBC or GCM should be used instead.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What makes Galois/Counter Mode (GCM) the preferred modern symmetric block cipher mode in TLS?",
            "GCM provides <b>Authenticated Encryption with Associated Data (AEAD)</b>: it delivers both high-speed encryption (confidentiality) and cryptographic integrity/authentication in a single pass without performance bottlenecks.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Key Stretching and name two common key stretching algorithms?",
            "Key stretching repeatedly hashes a password with salt (thousands of iterations) to make brute-force and rainbow table attacks computationally prohibitive.<br><br><b>Examples:</b> <b>PBKDF2</b>, <b>bcrypt</b>, <b>scrypt</b>, and <b>Argon2</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Cryptographic Salting?",
            "Adding a random unique string of characters to passwords before hashing, ensuring that two users with identical passwords produce <b>completely different hash outputs</b> and rendering precomputed <b>rainbow tables useless</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Steganography and how is it commonly implemented in digital files?",
            "The practice of hiding secret data within an ordinary, non-secret file (e.g., an image or audio file).<br><br>Commonly implemented using <b>Least Significant Bit (LSB)</b> insertion, altering the lowest bits of image pixels with imperceptible visual change.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Post-Quantum Cryptography (PQC)?",
            "Cryptographic algorithms (often lattice-based) specifically designed to be secure against attacks by both quantum computers and classical computers, intended to replace vulnerable RSA and ECC ciphers.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is a Certificate Signing Request (CSR)?",
            "A formatted request generated by an applicant containing their <b>public key and identifying details</b> (FQDN, organization), submitted to a Certificate Authority (CA) to be signed into a digital certificate.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is the difference between a Root CA and an Intermediate CA?",
            "<b>Root CA:</b> The top-level trust anchor holding the master self-signed certificate, kept securely offline to prevent compromise.<br><br><b>Intermediate CA:</b> Subordinate CA signed by the Root CA that handles day-to-day certificate issuance to end entities.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),

    ]
    return cards

if __name__ == "__main__":
    print(f"Domain 1: {len(get_domain1_notes())} notes, {len(get_domain1_flashcards())} cards")
