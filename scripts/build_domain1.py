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

## 🎯 Objective Overview
Domain 1 Objective 1.4 covers the foundational cryptographic principles, algorithms, data protection mechanics, and Public Key Infrastructure (PKI) tested on the CompTIA Security+ SY0-701 exam.

---

## 1. Symmetric vs. Asymmetric Encryption

```
                    ┌───────────────────────────────┐
                    │     CRYPTOGRAPHIC CIPHERS     │
                    └───────────────┬───────────────┘
                     ┌──────────────┴──────────────┐
                     ▼                             ▼
       ┌───────────────────────────┐ ┌───────────────────────────┐
       │   SYMMETRIC ENCRYPTION    │ │   ASYMMETRIC ENCRYPTION   │
       │    (Single Shared Key)    │ │    (Public/Private Pair)  │
       ├───────────────────────────┤ ├───────────────────────────┤
       │ • 1 Key encrypts &        │ │ • Public Key encrypts /   │
       │   decrypts                │ │   verifies signatures     │
       │ • Extremely fast          │ │ • Private Key decrypts /  │
       │ • Low CPU overhead        │ │   creates signatures      │
       │ • Ideal for bulk data     │ │ • Computationally slow    │
       │ • Problem: Key exchange   │ │ • Solves key distribution │
       │ • No non-repudiation      │ │ • Provides non-repudiation│
       └───────────────────────────┘ └───────────────────────────┘
```

| Feature | Symmetric Encryption | Asymmetric Encryption |
| :--- | :--- | :--- |
| **Key Usage** | Single shared secret key for both encryption and decryption. | Key pair: Public key (encrypt/verify) and Private key (decrypt/sign). |
| **Speed** | Extremely fast; computationally lightweight. | Computationally intensive; slow for large data payloads. |
| **Primary Use Cases** | Bulk data encryption (data at rest, full disk, file encryption, TLS session traffic). | Key exchange, digital signatures, identity verification. |
| **Common Algorithms** | **AES** (128/192/256-bit), **3DES**, **Blowfish**, **Twofish**, **ChaCha20**. | **RSA** (2048-4096 bit), **ECC** (Elliptic Curve Cryptography), **Diffie-Hellman (DH)**. |

### Block Ciphers vs. Stream Ciphers
- **Block Ciphers:** Encrypt data in fixed-size chunks (e.g., AES uses 128-bit blocks).
- **Stream Ciphers:** Encrypt data bit-by-bit or byte-by-byte in real time (e.g., ChaCha20, legacy RC4).

### Block Cipher Modes:
- **ECB (Electronic Codebook):** Insecure. Encrypts identical plaintext blocks into identical ciphertext blocks, preserving visual/structural patterns.
- **CBC (Cipher Block Chaining):** XORs plaintext blocks with previous ciphertext blocks using an IV.
- **CTR (Counter):** Turns block cipher into stream cipher using incremental counter values.
- **GCM (Galois/Counter Mode):** Gold standard. Delivers **Authenticated Encryption with Associated Data (AEAD)** with high-speed parallel processing.

---

## 2. States of Digital Data & Cryptographic Protections

1. **Data at Rest:** Inactive data in storage.
   - *Protections:* Full Disk Encryption (FDE / BitLocker), Self-Encrypting Drives (SED), Database Transparent Data Encryption (TDE).
2. **Data in Transit (in Motion):** Data traversing networks.
   - *Protections:* TLS 1.3, IPsec (ESP), SSH, HTTPS, MACsec.
3. **Data in Use (in Processing):** Data loaded into system RAM and CPU registers.
   - *Protections:* Hardware secure enclaves (Intel SGX, AMD SEV) and **Homomorphic Encryption** (computations directly on encrypted ciphertext without decrypting).

---

## 3. Key Exchange & Perfect Forward Secrecy (PFS)

- **The Key Exchange Problem:** Safely agreeing on a symmetric session key over an insecure network.
- **Diffie-Hellman (DH):** Mathematical key agreement protocol based on discrete logarithms.
- **Ephemeral Diffie-Hellman (DHE / ECDHE):** Generates temporary, single-session keys discarded immediately after use.
- **Perfect Forward Secrecy (PFS):** Architectural property ensuring that compromising a server's long-term private key in the future cannot decrypt recorded historical session traffic. Mandated by TLS 1.3.

---

## 4. Hardware Security Processors & Key Stretching

### TPM vs. HSM:
- **TPM (Trusted Platform Module):** Motherboard microchip anchoring endpoint hardware roots of trust, Secure Boot (PCR measurement hashes), and BitLocker keys.
- **HSM (Hardware Security Module):** Dedicated enterprise appliance for high-throughput CA root key storage, tamper-evident self-zeroing memory, and payment processing.

### Key Stretching & Passwords:
- **Cryptographic Salt:** Random per-user value preventing rainbow tables.
- **Cryptographic Pepper:** Secret constant stored separately from database.
- **Algorithms:** **Argon2** (memory-hard gold standard), **bcrypt** (Blowfish-based), **scrypt** (memory-intensive), **PBKDF2** (iterative HMAC).

### Post-Quantum Cryptography (PQC):
- **Shor's Algorithm:** Quantum threat that solves prime factoring and discrete logs, completely breaking RSA, DH, and ECC.
- **Grover's Algorithm:** Halves effective symmetric/hash key strength (mitigated by AES-256 and SHA-384/512).
- **NIST Standards:** Lattice-based cryptography including ML-KEM (Kyber) and ML-DSA (Dilithium).

---

## 5. Obfuscation Techniques

- **Steganography:** Concealing secret data inside cover media (images/audio) using Least Significant Bit (LSB) embedding.
- **Tokenization:** Replacing sensitive data (credit card PAN) with non-sensitive surrogate tokens mapped via a secure Token Vault, reducing PCI-DSS scope.
- **Data Masking:** Hiding sensitive digits (e.g., `****-1234`). Static masking permanently alters copied databases for testing; Dynamic masking alters displays at runtime based on user roles.

---

## 6. Cryptographic Hashing & Digital Signatures

- **Hash Properties:** One-way, deterministic, fixed length, collision-resistant, avalanche effect.
- **Algorithms:** SHA-2 (SHA-256/512), SHA-3 (Keccak). Deprecated: MD5, SHA-1.
- **HMAC:** Keyed hash providing **Integrity and Authenticity**, but not non-repudiation.
- **Digital Signatures:** Sender hashes message and encrypts the hash with their **Private Key**; recipient decrypts with sender's **Public Key** and compares hashes. Proves **Integrity**, **Authentication**, and **Non-Repudiation**.

---

## 7. Blockchain & Distributed Ledger Technology (DLT)

- **Distributed Ledger:** Replicated, decentralized peer-to-peer transaction record.
- **Immutability:** Each block stores the cryptographic hash of the previous block; tampering with historical blocks breaks the hash chain.
- **Consensus:** Proof of Work (PoW) computational hashing vs. Proof of Stake (PoS) token staking.
- **Smart Contracts:** Self-executing code stored on the blockchain executing automatically on preset conditions.
- **Cybersecurity Uses:** Supply chain provenance, Software Bill of Materials (SBOM) integrity, and immutable audit logging.

---

## 8. Public Key Infrastructure (PKI)

```
       [ Root CA (Offline) ] ──► [ Intermediate CA (Online) ] ──► [ End-Entity Cert ]
```

- **Certificate Authority (CA):** Issues, signs, and revokes digital certificates.
- **Registration Authority (RA):** Verifies identity of applicants before CA issues certificate.
- **Certificate Signing Request (CSR):** Submission containing applicant's public key and identity proofs.
- **Revocation Checks:**
  - **CRL:** Periodic static list of revoked serials (latency gap).
  - **OCSP:** Real-time query to CA responder (privacy and load bottleneck).
  - **OCSP Stapling:** Web server caches signed CA response and staples it to TLS handshake, solving latency and privacy issues.

---

## 9. Digital Certificates (X.509)

### Common Formats:
- **PEM (.pem, .crt, .cer):** Base64 ASCII text beginning with `-----BEGIN CERTIFICATE-----`.
- **DER (.der):** Binary certificate format common in Java.
- **PKCS#12 (.pfx, .p12):** Password-protected binary holding **both public certificate and private key** (used for server migrations).
- **PKCS#7 (.p7b):** Cryptographic message syntax holding certificate chain, **never includes private key**.

### Certificate Types & Validation:
- **Wildcard (`*.domain.com`):** Secures domain and immediate subdomains.
- **Subject Alternative Name (SAN):** Secures multiple distinct FQDNs and IP addresses.
- **Validation Tiers:** Domain Validation (DV), Organization Validation (OV), Extended Validation (EV).

---

## 🔗 Day 03 In-Depth Video Guides
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 012 - Public Key Infrastructure - CA, RA, CRL & OCSP Stapling|Video 012: PKI Architecture & OCSP Stapling]]
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 013 - Encrypting Data - Symmetric vs Asymmetric Ciphers & Data States|Video 013: Encrypting Data & Cipher Modes]]
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 014 - Key Exchange - Diffie-Hellman, ECDHE & Perfect Forward Secrecy|Video 014: Key Exchange & PFS]]
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 015 - Encryption Technologies - TPM, HSM, Key Stretching & Post-Quantum|Video 015: TPM, HSM, Key Stretching & PQC]]
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 016 - Obfuscation - Steganography, Tokenization & Data Masking|Video 016: Obfuscation & Tokenization]]
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 017 - Hashing and Digital Signatures - SHA-2, SHA-3, HMAC & Non-Repudiation|Video 017: Hashing, HMAC & Digital Signatures]]
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 018 - Blockchain Technology - Distributed Ledgers, Immutability & Smart Contracts|Video 018: Blockchain & Smart Contracts]]
- [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 019 - Certificates - X.509, Formats, Wildcards & SAN Types|Video 019: Digital Certificates & Formats]]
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
            "What are the three fundamental states of digital data in security architecture?",
            "1. <b>Data at Rest</b><br>2. <b>Data in Transit (in Motion)</b><br>3. <b>Data in Use (in Processing)</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In data security, what is Data at Rest?",
            "Static data stored on physical media (e.g., SSDs, hard drives, databases, backups).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In data security, what is Data in Transit (in Motion)?",
            "Data actively traversing internal or untrusted networks (e.g., TLS, IPsec, SSH).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In data security, what is Data in Use (in Processing)?",
            "Data loaded unencrypted into volatile RAM, CPU registers, or cache during active execution.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Homomorphic Encryption?",
            "Enables mathematical computations to be executed directly on encrypted ciphertext without decrypting it first.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What are the primary operational differences between Symmetric and Asymmetric encryption?",
            "1. <b>Key Count</b><br>2. <b>Processing Speed</b><br>3. <b>Key Distribution</b><br>4. <b>Primary Use Cases</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Symmetric Encryption?",
            "Uses a single shared secret key for both encryption and decryption; extremely fast for bulk data.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Asymmetric Encryption (Public Key Cryptography)?",
            "Uses mathematically paired public and private keys for secure key exchange and digital signatures.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the Advanced Encryption Standard (AES) and what key sizes does it support?",
            "The global standard symmetric 128-bit block cipher supporting <b>128, 192, and 256-bit</b> keys.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "Why is Elliptic Curve Cryptography (ECC) preferred over RSA on mobile and IoT devices?",
            "Delivers equivalent cryptographic strength to RSA with vastly smaller keys, conserving CPU and battery.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between a Block Cipher and a Stream Cipher?",
            "<b>Block ciphers</b> encrypt fixed-size chunks (e.g., 128-bit blocks); <b>Stream ciphers</b> encrypt continuous bit-by-bit.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is ChaCha20 in modern cryptography?",
            "A high-speed, modern symmetric stream cipher widely used in TLS 1.3, WireGuard, and mobile devices.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "Why is Electronic Codebook (ECB) cipher mode prohibited in secure communications?",
            "Encrypts identical plaintext blocks into identical ciphertext blocks, preserving visible patterns.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What makes Galois/Counter Mode (GCM) the preferred modern symmetric block cipher mode?",
            "Provides <b>Authenticated Encryption with Associated Data (AEAD)</b>, delivering confidentiality and integrity at high speed.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Cipher Block Chaining (CBC) mode?",
            "XORs each plaintext block with the preceding ciphertext block using an Initialization Vector (IV).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Diffie-Hellman (DH) Key Agreement?",
            "An asymmetric protocol allowing two parties to securely generate a shared secret key over an insecure channel.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between Static Diffie-Hellman and Ephemeral Diffie-Hellman (DHE / ECDHE)?",
            "<b>Static DH</b> reuses long-term keys; <b>Ephemeral DH</b> generates disposable temporary keys per session.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Perfect Forward Secrecy (PFS)?",
            "Ensures past session traffic cannot be decrypted even if the server's long-term private key is compromised later.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between In-Band and Out-of-Band key exchange?",
            "<b>In-Band</b> exchanges keys over the same data channel; <b>Out-of-Band</b> delivers keys via a separate isolated channel.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between a Trusted Platform Module (TPM) and a Hardware Security Module (HSM)?",
            "<b>TPM</b> is an onboard endpoint microchip for hardware roots of trust; <b>HSM</b> is an enterprise appliance for centralized key operations.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the role of the TPM Endorsement Key (EK)?",
            "A permanent private key burned into the TPM silicon at manufacture, establishing device authenticity.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In a TPM, what is the role of Platform Configuration Registers (PCRs)?",
            "Store cryptographic hashes of boot firmware and OS loader states to verify <b>Secure Boot</b> integrity.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What are the four widely recognized key stretching algorithms?",
            "1. <b>PBKDF2</b><br>2. <b>bcrypt</b><br>3. <b>scrypt</b><br>4. <b>Argon2</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Key Stretching?",
            "Repeatedly hashing passwords through thousands of iterations to thwart GPU brute-force and rainbow table attacks.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In password security, what is Cryptographic Salting?",
            "Adding unique random characters to each password before hashing to defeat precomputed rainbow tables.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In password security, what is a Cryptographic Pepper?",
            "A secret constant value added to passwords before hashing, stored separately from the database.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In password hashing, what is Argon2?",
            "The modern gold-standard password stretching algorithm offering memory-hard security and side-channel resistance.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In password hashing, what is bcrypt?",
            "A key stretching algorithm based on the Blowfish cipher with an adaptable, scalable work factor.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In password hashing, what is scrypt?",
            "A memory-hard key derivation function specifically designed to defeat GPU and ASIC hardware mining rigs.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Post-Quantum Cryptography (PQC)?",
            "Cryptographic algorithms (typically lattice-based) secure against attacks by both quantum and classical supercomputers.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "How does Shor's Algorithm threaten modern cybersecurity?",
            "A quantum algorithm that efficiently factors large primes and solves discrete logs, completely breaking RSA, DH, and ECC.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "How does Grover's Algorithm impact symmetric ciphers and hash functions?",
            "Reduces effective key security by half, requiring AES-256 and SHA-384/512 to maintain quantum resilience.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What are the three primary methods of data obfuscation?",
            "1. <b>Steganography</b><br>2. <b>Tokenization</b><br>3. <b>Data Masking</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Steganography?",
            "The practice of concealing secret data inside ordinary non-secret cover media (e.g., images, audio, video).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "How is Least Significant Bit (LSB) insertion used in digital steganography?",
            "Replaces the lowest-order bit of each pixel or audio sample with secret payload bits with zero human-perceptible change.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Tokenization?",
            "Replacing sensitive data (e.g., credit card PAN) with an unrelated random surrogate token mapped via a secure vault.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "How does Tokenization reduce PCI-DSS compliance scope for merchants?",
            "Merchants never store raw payment card data, rendering stolen token databases useless to attackers.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is Data Masking?",
            "Obscuring specific sensitive data characters for unauthorized viewers while preserving structural formatting.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between Static Data Masking and Dynamic Data Masking?",
            "<b>Static</b> permanently alters copied database data for dev/test; <b>Dynamic</b> masks data in real-time based on user role.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What are the four core properties of a cryptographic hash function?",
            "1. <b>One-Way (Irreversible)</b><br>2. <b>Deterministic</b><br>3. <b>Collision-Resistant</b><br>4. <b>Avalanche Effect</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In cryptographic hashing, what is Collision Resistance?",
            "The mathematical difficulty of finding two different input messages that produce the identical hash digest.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In cryptographic hashing, what is the Avalanche Effect?",
            "A property where altering a single input bit radically changes 50%+ of the output hash digest.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between MD5 and SHA-256?",
            "<b>MD5 (128-bit)</b> is broken by collision vulnerabilities; <b>SHA-256</b> is the current secure industry standard.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is an HMAC (Hash-based Message Authentication Code)?",
            "Combines a cryptographic hash function with a shared secret key to provide both <b>Integrity</b> and <b>Authenticity</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "How does a Digital Signature work to provide both Integrity and Non-Repudiation?",
            "Sender hashes message and encrypts hash with their <b>Private Key</b>; recipient decrypts with sender's <b>Public Key</b> to verify.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "Why can neither a hash nor symmetric encryption provide Non-Repudiation?",
            "Hashes lack proof of identity, and symmetric keys are shared; only an asymmetric private key is uniquely held.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What are the four foundational pillars of Blockchain technology?",
            "1. <b>Distributed Ledger</b><br>2. <b>Cryptographic Block Hashing</b><br>3. <b>Consensus Mechanisms</b><br>4. <b>Smart Contracts</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "In blockchain technology, what is a Distributed Ledger?",
            "A decentralized, synchronized database replicated across independent network nodes without a single central authority.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "How does cryptographic block hashing provide Immutability in blockchain?",
            "Each block embeds the hash of the preceding block; tampering with any record breaks all subsequent cryptographic links.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is a Smart Contract?",
            "Self-executing program code stored on a blockchain that runs automatically when predetermined conditions are met.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What is the difference between Proof of Work (PoW) and Proof of Stake (PoS) consensus?",
            "<b>PoW</b> relies on intensive mathematical puzzle computation; <b>PoS</b> selects validators based on staked token assets.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 Cryptography"
        ),
        (
            "What are the five primary architectural components of a Public Key Infrastructure (PKI)?",
            "1. <b>Certificate Authority (CA)</b><br>2. <b>Registration Authority (RA)</b><br>3. <b>Certificate Revocation List (CRL)</b><br>4. <b>Online Certificate Status Protocol (OCSP)</b><br>5. <b>Digital Certificates</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "In PKI, what is a Certificate Authority (CA)?",
            "The trusted entity that validates, issues, digitally signs, and manages public key certificates.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "In PKI, what is a Registration Authority (RA)?",
            "The identity-verification entity that vets applicants and approves CSRs before submitting them to the CA.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is a Certificate Signing Request (CSR)?",
            "An applicant's formatted submission containing their public key and identity details, requesting CA signature.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is the difference between a Root CA and an Intermediate CA?",
            "<b>Root CA</b> holds the master self-signed trust anchor kept offline; <b>Intermediate CA</b> issues operational certificates.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is the difference between a Certificate Revocation List (CRL) and OCSP?",
            "<b>CRL</b> is a periodically published static list of revoked certs; <b>OCSP</b> is an interactive real-time status query.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What problem does OCSP Stapling solve?",
            "Web servers query the CA periodically and staple the signed status to the TLS handshake, preserving client privacy and speed.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What are the four major X.509 certificate formats and file extensions?",
            "1. <b>PEM (.pem, .crt, .cer)</b><br>2. <b>DER (.der)</b><br>3. <b>PKCS#12 (.pfx, .p12)</b><br>4. <b>PKCS#7 (.p7b)</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is the PEM certificate format?",
            "Base64 ASCII encoded text format beginning with '-----BEGIN CERTIFICATE-----', standard on Linux/Apache.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is the DER certificate format?",
            "Binary encoded certificate format commonly used in Java platforms and Windows operating systems.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "Which certificate file format bundles both the public certificate and the private key in a password-protected file?",
            "<b>PKCS#12 (.pfx or .p12)</b>.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is the PKCS#7 (.p7b) certificate format?",
            "Cryptographic message format storing public certificates and CA chains, which never includes the private key.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is a Wildcard Certificate?",
            "Secures a base domain and all first-level subdomains using an asterisk (e.g., <b>*.example.com</b>).",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is a Subject Alternative Name (SAN) certificate?",
            "Uses the X.509 SAN extension to secure multiple distinct domain names and IP addresses on a single certificate.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What are the three public SSL/TLS certificate validation tiers?",
            "1. <b>Domain Validation (DV)</b><br>2. <b>Organization Validation (OV)</b><br>3. <b>Extended Validation (EV)</b>",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "In PKI, what is a Domain Validation (DV) certificate?",
            "Verifies domain control only via automated DNS or email; fastest issuance with baseline trust.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "In PKI, what is an Extended Validation (EV) certificate?",
            "Requires rigorous legal and physical entity vetting by the CA, providing the highest level of assurance.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),
        (
            "What is Certificate Pinning in mobile and application security?",
            "Hardcodes the expected server certificate or public key in client application code to block rogue CA spoofing.",
            "SY0-701 SY0-701::Domain1 SY0-701::1.4 PKI"
        ),

    ]
    return cards

if __name__ == "__main__":
    print(f"Domain 1: {len(get_domain1_notes())} notes, {len(get_domain1_flashcards())} cards")
