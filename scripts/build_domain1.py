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
            "A security control implemented and enforced by automated hardware, software, or firmware systems.<br><br><b>Examples:</b> Firewalls, IDS/IPS, Access Control Lists (ACLs), endpoint encryption, antivirus software.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is a Managerial (Administrative) security control?",
            "A security control that provides strategic guidance, administrative oversight, and governance for managing cybersecurity risks and organizational policies.<br><br><b>Examples:</b> Acceptable Use Policies (AUP), risk assessments, vulnerability management plans, third-party vendor audits.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is an Operational security control?",
            "A security control implemented and executed primarily by people during day-to-day organizational procedures and human practices.<br><br><b>Examples:</b> Security awareness training, periodic access reviews, backup verification procedures, guard patrols.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is a Physical security control?",
            "A security control that establishes tangible, real-world physical barriers or safeguards to protect hardware, facilities, and personnel from physical contact or unauthorized physical access.<br><br><b>Examples:</b> Door locks, perimeter fencing, security lighting, bollards, access control vestibules (mantraps), CCTV.",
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
            "What is the primary function and purpose of a Preventive security control?",
            "Proactively blocks, prevents, or stops an unauthorized action or security incident <i>before</i> it can occur.<br><br><b>Examples:</b> Firewall blocking rules, Intrusion Prevention Systems (IPS), biometric locks, principle of least privilege.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function and purpose of a Deterrent security control?",
            "Discourages potential attackers by visibly signaling defenses and the threat of consequences or detection, reducing the likelihood of an attack attempt.<br><br><b>Examples:</b> Warning signs ('Authorized Personnel Only / Violators Will Be Prosecuted'), visible CCTV cameras, security lighting, guard dogs.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function and purpose of a Detective security control?",
            "Identifies, discovers, and alerts on security events, policy violations, or unauthorized actions <i>during or after</i> they occur.<br><br><b>Examples:</b> Intrusion Detection Systems (IDS), log reviews, audit trails, security cameras (recorded footage review), motion sensors.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function and purpose of a Corrective security control?",
            "Mitigates damage, repairs harm, and restores affected systems or operations to a normal, secure state <i>after</i> an incident is detected.<br><br><b>Examples:</b> Restoring clean data from backups, terminating a malicious process, quarantining malware, applying a security patch.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function and purpose of a Compensating security control?",
            "An alternative or substitute safeguard implemented to satisfy a security requirement when a primary control is unfeasible, impractical, or too costly.<br><br><b>Examples:</b> Placing an unpatchable legacy OT machine on an isolated VLAN with strict network segmentation and dedicated monitoring.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the primary function and purpose of a Directive security control?",
            "Specifies required, acceptable, or prohibited human actions through formal administrative policies, mandates, or behavioral rules.<br><br><b>Examples:</b> Acceptable Use Policy (AUP), Clean Desk Policy mandates, mandatory compliance guidelines.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.1 SecurityControls"
        ),
        (
            "What is the difference between a Preventive control and a Detective control?",
            "<b>Preventive Control:</b> Proactively stops a security incident before it can happen (e.g., firewall rule, IPS, door lock).<br><br><b>Detective Control:</b> Identifies and alerts on security events during or after they occur (e.g., security camera footage review, IDS, log audit).",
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
            "What is Confidentiality in the CIA Triad, and what are its primary safeguards?",
            "Ensures that sensitive information is protected from unauthorized viewing, access, or disclosure.<br><br><b>Primary Safeguards:</b> Symmetric/asymmetric encryption (AES-256, TLS 1.3), Access Control Lists (ACLs), multi-factor authentication (MFA), steganography.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is Integrity in the CIA Triad, and what are its primary safeguards?",
            "Ensures that information and systems are accurate, complete, and protected against unauthorized modification, alteration, or tampering.<br><br><b>Primary Safeguards:</b> Cryptographic hashing (SHA-256), digital signatures, Message Authentication Codes (HMAC), File Integrity Monitoring (FIM).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is Availability in the CIA Triad, and what are its primary safeguards?",
            "Ensures that authorized users have timely, reliable, and uninterrupted access to information, systems, and resources when needed.<br><br><b>Primary Safeguards:</b> Redundancy, RAID storage, high-availability clustering, uninterruptible power supplies (UPS), fault tolerance, routine backups.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        (
            "What is File Integrity Monitoring (FIM), and which pillar of the CIA Triad does it enforce?",
            "<b>File Integrity Monitoring (FIM)</b> continuously monitors and computes cryptographic hashes of critical OS binaries and configuration files against a known-good baseline to detect unauthorized tampering or malware.<br><br>It strictly enforces <b>Integrity</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 CIA_Triad"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - Non-Repudiation
        # =========================================================================
        (
            "What is Non-Repudiation, and how is it cryptographically achieved?",
            "<b>Non-Repudiation</b> guarantees that a sender cannot deny having sent a message or initiated an action.<br><br>It is achieved using <b>Asymmetric Digital Signatures</b>: the sender encrypts a hash of the message with their <b>private key</b>. The recipient verifies it with the sender's <b>public key</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 NonRepudiation"
        ),
        (
            "Why can neither a cryptographic hash nor symmetric encryption provide Non-Repudiation?",
            "1. <b>Hashing alone:</b> Proves integrity, but anyone can calculate the hash of a message; it does not prove origin.<br>2. <b>Symmetric encryption:</b> Both sender and recipient share the <i>identical</i> secret key, meaning either party could have created the ciphertext.<br><br>Only <b>Asymmetric Digital Signatures</b> guarantee non-repudiation because only the sender possesses the unique Private Key.",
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
            "The initial step where an entity claims an identity to a system.<br><br><b>Examples:</b> Entering a username, presenting an employee badge number, entering an email address.<br><i>Note: Identification does NOT prove identity; it merely asserts it.</i>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In the I-AAA identity framework, what is Authentication?",
            "The step where an entity proves their claimed identity by supplying one or more verified credentials.<br><br><b>Examples:</b> Providing a password, scanning a fingerprint, entering a TOTP authenticator code.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In the I-AAA identity framework, what is Authorization?",
            "The process of determining and enforcing what resources, systems, or actions an authenticated identity is permitted to access.<br><br><b>Examples:</b> Role-Based Access Control (RBAC), file permissions (Read/Write/Execute), administrative privileges.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In the I-AAA identity framework, what is Accounting?",
            "The continuous tracking, logging, and auditing of user actions, session durations, and resource consumption to ensure accountability.<br><br><b>Examples:</b> Authentication audit logs, Syslog, firewall connection records, SIEM ingestion.",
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
            "A knowledge-based credential that the user memorizes and holds in their mind.<br><br><b>Examples:</b> Passwords, PINs, passphrases, answers to security questions (KBA).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Something You Have' factor?",
            "A possession-based credential represented by a physical object or device in the user's possession.<br><br><b>Examples:</b> Smart cards, hardware tokens (YubiKey), USB dongles, smartphone running a TOTP authenticator app.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Something You Are' factor?",
            "A biological or physical characteristic unique to the human body (biometrics).<br><br><b>Examples:</b> Fingerprint scan, facial recognition, iris scan, retina scan, voiceprint.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Somewhere You Are' factor?",
            "A location-based attribute that verifies the physical or geographic location of the user attempting access.<br><br><b>Examples:</b> GPS geolocation coordinates, IP geofencing, wireless access point proximity.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "In authentication, what is the 'Something You Do' factor?",
            "A behavioral biometric characteristic based on unique, measurable patterns of human physical action or cadence.<br><br><b>Examples:</b> Keystroke typing dynamics/cadence, signature velocity, walking gait analysis.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        (
            "Why is requiring both a password and a 6-digit numeric PIN NOT considered Multi-Factor Authentication (MFA)?",
            "Because both credentials belong to the <b>same authentication factor</b> ('Something You Know'). True MFA strictly requires credentials from <b>two or more DIFFERENT factor categories</b> (e.g., password [know] + authenticator token [have]).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 AAA"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - Gap Analysis
        # =========================================================================
        (
            "What is a security Gap Analysis, and what two states does it compare?",
            "A structured evaluation comparing an organization's <b>Current State</b> (existing security controls, posture, and configurations) against a <b>Desired Future State</b> (a target standard or regulation such as NIST CSF 2.0, CIS Controls v8, or ISO 27001) to identify missing controls and guide remediation.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 GapAnalysis"
        ),
        # =========================================================================
        # 1.2 Fundamental Security Concepts - Zero Trust Architecture (Enumeration & Breakdowns)
        # =========================================================================
        (
            "What is the foundational philosophy of Zero Trust Architecture?",
            "<b>'Never trust, always verify.'</b> It eliminates implicit trust based on network location (inside vs. outside perimeter), assumes breach, verifies every access attempt explicitly, and enforces least privilege access.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In Zero Trust Architecture, what is the difference between the PDP and the PEP?",
            "<b>PDP (Policy Decision Point):</b> Located in the Control Plane; evaluates context, credentials, and policies to decide whether access is granted.<br><br><b>PEP (Policy Enforcement Point):</b> Located in the Data Plane; intercepts user traffic and enforces the PDP's decision.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "What are the two functional sub-components of the Policy Decision Point (PDP) in NIST SP 800-207 Zero Trust?",
            "1. <b>Policy Engine (PE)</b><br>2. <b>Policy Administrator (PA)</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In NIST SP 800-207 Zero Trust, what is the role of the Policy Engine (PE)?",
            "The decision-making component of the Policy Decision Point (PDP). It evaluates enterprise access rules against contextual inputs (user identity, device posture, location, threat intelligence) to make the ultimate decision whether access should be granted, denied, or revoked.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In NIST SP 800-207 Zero Trust, what is the role of the Policy Administrator (PA)?",
            "The control plane execution component of the Policy Decision Point (PDP). Upon receiving a decision from the Policy Engine, the PA issues dynamic commands to the Policy Enforcement Point (PEP) to establish, modify, or terminate the communication channel.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In NIST SP 800-207 Zero Trust, what is the role of the Policy Enforcement Point (PEP)?",
            "The data plane component that directly intercepts, monitors, and terminates network connections between a subject and an enterprise resource based on commands from the Policy Administrator (PA).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.2 ZeroTrust"
        ),
        (
            "In Zero Trust Architecture, how does East-West traffic inspection differ from traditional North-South perimeter inspection?",
            "<b>North-South Traffic:</b> Network packets crossing the perimeter between the external internet and internal network (handled by traditional firewalls).<br><br><b>East-West Traffic:</b> Lateral packets traveling between servers, containers, or workloads <i>within</i> the data center. Zero Trust uses <b>Microsegmentation</b> to inspect East-West traffic, preventing lateral movement if one node is compromised.",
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
