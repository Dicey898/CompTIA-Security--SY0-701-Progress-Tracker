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
        # =========================================================================
        # 1.1 Security Controls - Categories (Enumeration & Individual Breakdowns)
        # =========================================================================
        (
            "What are the four primary categories of security controls defined in CompTIA Security+ SY0-701?",
            "1. <b>Technical (Logical)</b><br>2. <b>Managerial (Administrative)</b><br>3. <b>Operational</b><br>4. <b>Physical</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is a Technical (Logical) security control?",
            "Enforced by automated technology, software, or hardware systems (e.g., firewalls, ACLs, encryption).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is a Managerial (Administrative) security control?",
            "Administrative oversight, governance, and risk policies (e.g., AUP, risk assessments, vetting).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is an Operational security control?",
            "Executed by people during day-to-day human routines (e.g., awareness training, guard patrols).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is a Physical security control?",
            "Tangible real-world barriers protecting hardware and facilities (e.g., door locks, fences, bollards).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        # =========================================================================
        # 1.1 Security Controls - Functional Types (Enumeration & Individual Breakdowns)
        # =========================================================================
        (
            "What are the six primary functional types (control functions) of security controls in CompTIA Security+ SY0-701?",
            "1. <b>Preventive</b><br>2. <b>Deterrent</b><br>3. <b>Detective</b><br>4. <b>Corrective</b><br>5. <b>Compensating</b><br>6. <b>Directive</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function of a Preventive security control?",
            "Stops an attack or unauthorized event before it can occur (e.g., firewall rule, IPS, lock).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function of a Deterrent security control?",
            "Discourages attackers by signaling active defenses or consequences (e.g., warning sign, guard dog).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function of a Detective security control?",
            "Discovers and alerts on security events during or after occurrence (e.g., IDS, audit logs).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function of a Corrective security control?",
            "Reverses damage and restores normal operations after an incident (e.g., backup restore, patch).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function of a Compensating security control?",
            "An alternative safeguard deployed when a primary control is unfeasible (e.g., VLAN isolation).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function of a Directive security control?",
            "Mandates required human behavior through formal policy rules (e.g., Acceptable Use Policy).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the difference between a Preventive control and a Detective control?",
            "<b>Preventive</b> stops attacks beforehand; <b>Detective</b> alerts on events during or after.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - CIA Triad (Enumeration & Breakdowns)
        # =========================================================================
        (
            "What are the three core pillars of the CIA Triad?",
            "1. <b>Confidentiality</b><br>2. <b>Integrity</b><br>3. <b>Availability</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is Confidentiality in the CIA Triad?",
            "Prevents unauthorized disclosure or viewing of sensitive data (e.g., encryption, ACLs).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is Integrity in the CIA Triad?",
            "Prevents unauthorized modification or tampering of data (e.g., hashing, digital signatures).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is Availability in the CIA Triad?",
            "Ensures timely, reliable resource access for authorized users (e.g., redundancy, RAID, backups).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is File Integrity Monitoring (FIM), and which pillar of the CIA Triad does it enforce?",
            "Hashes critical OS files to detect unauthorized changes; enforces <b>Integrity</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - Non-Repudiation
        # =========================================================================
        (
            "What is Non-Repudiation, and how is it cryptographically achieved?",
            "Proves a sender cannot deny an action, achieved via <b>asymmetric digital signatures</b> (private key signs, public key verifies).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 NonRepudiation"
        ),
        (
            "Why can neither a cryptographic hash nor symmetric encryption provide Non-Repudiation?",
            "Hashes lack origin proof, and symmetric keys are shared; only an asymmetric private key is uniquely held.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 NonRepudiation"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - I-AAA Framework (Enumeration & Breakdowns)
        # =========================================================================
        (
            "What are the four components of the I-AAA identity framework in sequence?",
            "1. <b>Identification</b><br>2. <b>Authentication</b><br>3. <b>Authorization</b><br>4. <b>Accounting</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In the I-AAA identity framework, what is Identification?",
            "Claiming an identity to a system without verification (e.g., username, badge ID).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In the I-AAA identity framework, what is Authentication?",
            "Proving claimed identity with valid credentials (e.g., password, biometrics, TOTP).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In the I-AAA identity framework, what is Authorization?",
            "Determining granted permissions and access rights (e.g., RBAC, read/write privileges).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In the I-AAA identity framework, what is Accounting?",
            "Logging and tracking user actions and sessions for auditability (e.g., Syslog, audit trails).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - Authentication Factors (Enumeration & Breakdowns)
        # =========================================================================
        (
            "What are the five recognized factors of authentication in identity security?",
            "1. <b>Something You Know</b><br>2. <b>Something You Have</b><br>3. <b>Something You Are</b><br>4. <b>Somewhere You Are</b><br>5. <b>Something You Do</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Something You Know' factor?",
            "Knowledge-based credentials memorized by the user (e.g., password, PIN, passphrase).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Something You Have' factor?",
            "Possession-based physical items or devices (e.g., smart card, YubiKey, authenticator app).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Something You Are' factor?",
            "Inherent biological or physical characteristics (e.g., fingerprint, facial recognition, iris scan).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Somewhere You Are' factor?",
            "Geographic or physical location attributes (e.g., GPS coordinates, IP geofencing).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Something You Do' factor?",
            "Behavioral biometric patterns and cadence (e.g., typing dynamics, walking gait).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "Why is requiring both a password and a 6-digit numeric PIN NOT considered Multi-Factor Authentication (MFA)?",
            "Both share the same factor ('Something You Know'); MFA requires two or more <i>different</i> factors.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - Gap Analysis
        # =========================================================================
        (
            "What is a security Gap Analysis, and what two states does it compare?",
            "Compares an organization's <b>Current State</b> against a <b>Desired Future State</b> to identify missing controls.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 GapAnalysis"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - Zero Trust Architecture (Enumeration & Breakdowns)
        # =========================================================================
        (
            "What is the foundational philosophy of Zero Trust Architecture?",
            "<b>'Never trust, always verify'</b>: eliminates implicit trust, assumes breach, and validates every access attempt.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In Zero Trust Architecture, what is the difference between the PDP and the PEP?",
            "<b>PDP (Control Plane)</b> decides access; <b>PEP (Data Plane)</b> intercepts and enforces access.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "What are the two functional sub-components of the Policy Decision Point (PDP) in NIST SP 800-207 Zero Trust?",
            "1. <b>Policy Engine (PE)</b><br>2. <b>Policy Administrator (PA)</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In NIST SP 800-207 Zero Trust, what is the role of the Policy Engine (PE)?",
            "The decision-making brain of the PDP that evaluates policy and context to approve or deny access.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In NIST SP 800-207 Zero Trust, what is the role of the Policy Administrator (PA)?",
            "The control plane executor that issues credentials and commands the PEP to establish or sever sessions.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In NIST SP 800-207 Zero Trust, what is the role of the Policy Enforcement Point (PEP)?",
            "The data plane gateway that directly intercepts, monitors, and terminates user connections.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In Zero Trust Architecture, how does East-West traffic inspection differ from traditional North-South perimeter inspection?",
            "<b>North-South</b> crosses perimeter boundaries; <b>East-West</b> travels laterally between internal workloads via microsegmentation.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        # =========================================================================
        # 1.2 Physical Security (Enumeration & Individual Breakdowns)
        # =========================================================================
        (
            "What are the primary physical perimeter security barriers used to secure a facility?",
            "1. <b>Fencing</b><br>2. <b>Gates</b><br>3. <b>Bollards</b><br>4. <b>Access Control Vestibules (Mantraps)</b><br>5. <b>Turnstiles</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is an Access Control Vestibule (Mantrap)?",
            "A double-door interlock enclosure requiring verification between doors to prevent tailgating.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is an anti-ram Bollard?",
            "A sturdy vertical post anchored into concrete to prevent vehicular ramming attacks.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is an Air Gap in security architecture?",
            "Complete physical and logical network disconnection from all external networks and the internet.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is a Faraday Cage or Faraday Bag?",
            "A conductive shielded enclosure that blocks electromagnetic fields and RF wireless signals.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is a Privacy Screen (Privacy Filter)?",
            "A polarized monitor cover that limits viewing angles to block visual shoulder surfing.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is a Cable Lock (Kensington Lock)?",
            "A metal security cable that physically fastens portable hardware to immovable fixtures.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is Two-Person Integrity (Dual Custody)?",
            "Requiring two authorized personnel to be simultaneously present to perform sensitive actions.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is the difference between Fail-Safe and Fail-Secure electronic door locks?",
            "<b>Fail-Safe</b> unlocks during power loss to preserve life; <b>Fail-Secure</b> stays locked to preserve security.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is the difference between an Optical Turnstile and a Mechanical Turnstile?",
            "<b>Optical</b> uses infrared sensors to detect unauthorized passage; <b>Mechanical</b> physically blocks movement via revolving arms.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is a Clean Desk Policy?",
            "A requirement that employees secure sensitive physical paperwork and media away from unattended desks.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What are the primary data center fire suppression systems evaluated in Security+?",
            "1. <b>Clean Agent Systems (FM-200 / Novec 1230)</b><br>2. <b>Dry-Pipe Sprinklers</b><br>3. <b>Wet-Pipe Sprinklers</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is a Clean Agent fire suppression system (e.g., FM-200, Novec 1230)?",
            "Discharges non-conductive chemical gas to extinguish fire without water or residue, protecting electronics.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is a Dry-Pipe fire suppression system?",
            "Keeps pipes unpressurized by water until a sensor triggers, preventing accidental water leakage on servers.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is the recommended server room humidity range, and what risks occur outside it?",
            "40% to 60%; below 40% causes electrostatic discharge (ESD), above 60% causes hardware corrosion.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is the recommended server room operating temperature range?",
            "64°F to 81°F (18°C to 27°C) to prevent thermal server shutdown and excessive cooling costs.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        (
            "What is TEMPEST in physical and electronic security?",
            "Standards and shielding designed to prevent eavesdropping on electromagnetic emanations from cables and screens.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 PhysicalSecurity"
        ),
        # =========================================================================
        # 1.2 Deception & Disruption Technologies (Enumeration & Individual Breakdowns)
        # =========================================================================
        (
            "What are the four primary deception technologies used in cybersecurity defense?",
            "1. <b>Honeypot</b><br>2. <b>Honeynet</b><br>3. <b>Honeytoken</b><br>4. <b>Honeyfile</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is a Honeypot?",
            "A decoy server running real or simulated services to attract, log, and study attackers.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is the difference between a Low-Interaction and High-Interaction Honeypot?",
            "<b>Low-Interaction</b> simulates limited ports/services with low risk; <b>High-Interaction</b> runs a real OS to capture complex attacks.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is a Honeynet?",
            "An entire decoy network of simulated servers and subnets mimicking enterprise infrastructure.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is a Honeytoken?",
            "Decoy data, fake API keys, or dummy credentials that trigger an alert if accessed.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is a Honeyfile?",
            "A decoy document planted on file shares that alerts security when opened.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is a Canary Token?",
            "A trackable unique resource (e.g., webhook URL, decoy document) that alerts defenders the moment it is accessed.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is DNS Sinkholing?",
            "Supplies false IP responses for malicious domains to redirect and sever malware C2 traffic.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "What is a Tarpit in active network defense?",
            "Deliberately delays incoming scan connections byte-by-byte to exhaust attacker tools and stall automated scans.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        (
            "Why do deception technologies produce exceptionally low false positive alert rates?",
            "Legitimate users and systems have zero operational reason to interact with decoy resources.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 Deception"
        ),
        # =========================================================================
        # 1.3 Change Management (Enumeration & Individual Breakdowns)
        # =========================================================================
        (
            "What are the three recognized types of changes in enterprise Change Management?",
            "1. <b>Standard Change</b><br>2. <b>Normal Change</b><br>3. <b>Emergency Change</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is a Standard Change in change management?",
            "A routine, low-risk, pre-approved change with an established procedure (e.g., monthly OS patch).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is a Normal Change in change management?",
            "A non-trivial system change requiring formal RFC documentation and CAB review.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is an Emergency Change in change management?",
            "An urgent fix for active outages or critical zero-days, evaluated by ECAB with retrospective paperwork.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What are five core components required in a formal Request for Change (RFC)?",
            "1. <b>Purpose & Justification</b><br>2. <b>Scope & Systems Impacted</b><br>3. <b>Risk & Impact Assessment</b><br>4. <b>Rollback (Backout) Plan</b><br>5. <b>Testing Results</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is a Request for Change (RFC) in change management?",
            "A formal proposal detailing the purpose, scope, risk analysis, and rollback procedure for a system modification.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is the primary role of the Change Advisory Board (CAB)?",
            "A cross-functional body that evaluates, prioritizes, and approves or rejects proposed system changes.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is the role of the Emergency Change Advisory Board (ECAB)?",
            "A smaller, rapid-response subset of the CAB that expedites urgent emergency change approvals.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "Why must every approved RFC include a Rollback (Backout) Plan?",
            "Provides tested instructions to quickly restore original baseline operations if a change fails.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is the 'Point of No Return' (cut-off time) in a change management plan?",
            "The pre-defined cut-off time when deployment must abort to execute the rollback plan before business hours.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is a Post-Implementation Review (PIR) in change management?",
            "A retrospective evaluation to confirm change success, update documentation, and log lessons learned.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        # =========================================================================
        # 1.3 Technical Change Management
        # =========================================================================
        (
            "What is the difference between Blue/Green Deployment and Canary Deployment?",
            "<b>Blue/Green</b> switches 100% of traffic between identical environments; <b>Canary</b> rolls out changes to a small user percentage first.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is Infrastructure as Code (IaC)?",
            "Managing and provisioning computing infrastructure through declarative, version-controlled code files.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is Configuration Drift in technical systems?",
            "Unintended system divergence from an approved baseline caused by ad-hoc manual changes over time.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is the difference between SAST and DAST in a CI/CD pipeline?",
            "<b>SAST</b> inspects uncompiled source code internally; <b>DAST</b> evaluates running applications externally.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is Software Composition Analysis (SCA) in CI/CD pipelines?",
            "Scans third-party open-source libraries and dependencies for known CVE vulnerabilities before building code.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is Secret Scanning in version control repositories?",
            "Automatically detects and blocks hardcoded passwords, private keys, or API tokens before they are pushed.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "Why should developers cryptographically sign Git commits?",
            "Proves code authorship and non-repudiation, ensuring commits were not altered or spoofed in transit.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "What is Immutable Infrastructure in cloud operations?",
            "Deploying fresh, newly configured server instances rather than modifying or patching live running servers.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.3 ChangeManagement"
        ),
        (
            "Why must production data be sanitized or masked before use in development and test environments?",
            "Protects sensitive customer PII and prevents regulatory compliance violations in lower-security tiers.",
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
