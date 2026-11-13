# Day 01: Security Controls, CIA Triad & Zero Trust

**Navigation:** *(First Day)* | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | [[Day 02 - Physical Security, Deception & Change Management|Next Day ▶]]  
**Exam Alignment:** Domain 1: General Security Concepts • CompTIA Objectives: **1.1 Security Controls & 1.2 Fundamental Concepts**

---

## 🎯 Day 01 Goals & Overview
Welcome to Day 01 of your 20-Day CompTIA Security+ (SY0-701) journey! Today establishes the foundational principles that govern all five domains of the examination. You will master how security controls are categorized, how the CIA Triad balances defense, the cryptographic mechanics of non-repudiation, the 4-stage I-AAA access framework, formal gap analysis, and the architectural planes of Zero Trust.

- [ ] Watch today's assigned Professor Messer YouTube modules (Videos #001 through #007).
- [ ] Review each video's dedicated deep-dive study note in `Day 01 - Deep Dives/`.
- [ ] Read and annotate the core Domain 1 vault notes:
  - [[01 - Domain 1 - General Security Concepts/1.1 - Security Controls & Types|1.1 Security Controls & Types]]
  - [[01 - Domain 1 - General Security Concepts/1.2 - Fundamental Security Concepts & Zero Trust|1.2 Fundamental Security Concepts & Zero Trust]]
- [ ] Import and drill today's expanded Anki flashcard deck: `Anki Decks/Daily Decks/Day01_Security_Controls_CIA_Triad__Zero_Trust.tsv` (19 cards).
- [ ] Complete the self-check recall challenge at the bottom of this note.

---

## 📺 Professor Messer Video Modules & Detailed Study Notes

Each video below links directly to its **YouTube stream** (preserving course playlist order) and its corresponding **in-depth study note**:

| Video # | Title & Topic | Watch Video | In-Depth Module Note | Core Focus |
| :---: | :--- | :---: | :--- | :--- |
| **001** | **How to Pass Your SY0-701 Exam in 2026** | [▶️ YouTube](https://www.youtube.com/watch?v=KiEptGbnEBc&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=1) | [[00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 001 - SY0-701 Exam Structure, Strategy & PBQ Mastery\|Video 001 Study Guide]] | 750/900 passing score, 90 mins, PBQ skip strategy, domain weights. |
| **002** | **Security Controls (1.1)** | [▶️ YouTube](https://www.youtube.com/watch?v=STM3EUvL7wg&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=2) | [[00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 002 - Security Controls - Categories & Functional Types\|Video 002 Study Guide]] | Categories (Technical, Managerial, Operational, Physical) vs Functions (Preventive, Detective, Corrective, Compensating, etc.). |
| **003** | **The CIA Triad (1.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=SBcDGb9l6yo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=3) | [[00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 003 - The CIA Triad - Deep-Dive & Safeguards\|Video 003 Study Guide]] | Confidentiality (Encryption, Steganography), Integrity (Hashing, FIM), Availability (RAID, HA, UPS). |
| **004** | **Non-repudiation (1.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=XxnCxPEllMg&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=4) | [[00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 004 - Non-Repudiation - Digital Signatures & Cryptographic Proof\|Video 004 Study Guide]] | Asymmetric digital signatures, private key signing, RFC 3161 timestamps, why hashing alone fails. |
| **005** | **AAA Framework (1.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=AhaZtj5P2a8&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=5) | [[00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 005 - AAA Framework - Identification & Authentication Factors\|Video 005 Study Guide]] | Identification, 5 authentication factors (know, have, are, somewhere, do), Authorization models, Accounting. |
| **006** | **Gap Analysis (1.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=cuTVyyS5C7M&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=6) | [[00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 006 - Gap Analysis - Baselines, Benchmarking & Frameworks\|Video 006 Study Guide]] | Current state vs Desired future state, NIST CSF 2.0, CIS Controls v8, remediation roadmaps. |
| **007** | **Zero Trust (1.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=zC_Pndpg8-c&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=7) | [[00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 007 - Zero Trust Architecture - NIST SP 800-207 & Planes\|Video 007 Study Guide]] | "Never trust, always verify", Control Plane (PDP: PE + PA) vs Data Plane (PEP), microsegmentation. |

---

## 🧠 High-Yield Concept Synthesis

### 1. Control Category vs Function Quick Matrix
CompTIA questions describe a real-world scenario and ask you to classify the control along both dimensions:

```
                            ┌───────────────────────────────┐
                            │    FUNCTION (The Purpose)     │
┌───────────────────────────┼───────────────────────────────┤
│ Technical + Preventive    │ Firewall rule, IPS, Smartcard │
│ Technical + Detective     │ SIEM alert, FIM, Syslog audit │
│ Technical + Corrective    │ Automated OS snapshot restore │
│ Managerial + Directive    │ Acceptable Use Policy (AUP)   │
│ Managerial + Preventive   │ Separation of duties policy   │
│ Operational + Preventive  │ Security awareness training   │
│ Operational + Detective   │ Manual visitor badge audit    │
│ Physical + Deterrent      │ Visible guard, warning sign   │
│ Physical + Preventive     │ Anti-ram bollards, mantrap    │
└───────────────────────────┴───────────────────────────────┘
```

### 2. The CIA Triad Pillars
- **Confidentiality:** Scrambling or hiding data so unauthorized observers cannot view it (*Encryption [AES-256, TLS 1.3], Access Controls, Steganography, Masking*).
- **Integrity:** Mathematically validating that data has not been modified or corrupted (*Cryptographic Hashing [SHA-256], Digital Signatures, File Integrity Monitoring [FIM]*).
- **Availability:** Guaranteeing systems remain responsive and accessible to authorized users (*Hardware redundancy, RAID 1/5/6/10, UPS/Generators, Load Balancers, 3-2-1 Backups*).

### 3. The Digital Signature Mechanics (Non-Repudiation)
- **Signing:** Sender runs a SHA-256 hash of the document, then encrypts the hash with their **PRIVATE KEY**.
- **Verifying:** Recipient decrypts the signature using the sender's **PUBLIC KEY** to recover the hash and compares it against their own independently calculated hash.
- **Proof:** Proves **Integrity** (hash matches), **Authentication** (proves sender's private key), and **Non-Repudiation** (sender cannot deny origination).

### 4. Zero Trust Architecture (NIST SP 800-207)
- **Philosophy:** *"Never trust, always verify."* Assume breach. No implicit trust inside the perimeter.
- **Control Plane:** Houses the **Policy Decision Point (PDP)**:
  - **Policy Engine (PE):** The brain; evaluates identity, device posture, and threat context to make access decisions.
  - **Policy Administrator (PA):** The executor; instructs the PEP to create or terminate secure sessions.
- **Data Plane:** Houses the **Policy Enforcement Point (PEP)** (firewalls, reverse proxies, CASB) that intercepts and enforces connections.
- **Microsegmentation:** Inspects and restricts **East-West** (lateral) traffic between servers, limiting the blast radius of any breach.

---

## 🗃️ Today's Anki Flashcard Deck
- **File:** `Anki Decks/Daily Decks/Day01_Security_Controls_CIA_Triad__Zero_Trust.tsv`
- **Card Count:** 19 high-yield cards (Optimized with bold memory triggers & mnemonics)
- **Anki Tag Filter:** `tag:SY0-701::Day01`

### Sample Flashcards Added:
1. *What are the two functional components of the Policy Decision Point (PDP) in NIST SP 800-207 Zero Trust?*
2. *Why does symmetric encryption fail to provide non-repudiation?*
3. *What are the five recognized factors of authentication in the AAA framework?*
4. *What are the six phases of conducting a security Gap Analysis?*
5. *What is the difference between North-South traffic and East-West traffic?*

---

## 🧠 End-of-Day Knowledge Challenge
Before moving to Day 02, verify that you can answer these without looking at your notes:
1. *Can you explain why a password + PIN is NOT Multi-Factor Authentication?*
2. *What is the difference between a Compensating control and a Corrective control?*
3. *How does File Integrity Monitoring (FIM) use hashing to detect zero-day tampering?*
4. *What role does an RFC 3161 Time Stamping Authority play in enforcing non-repudiation?*
5. *Which plane in Zero Trust handles actual application data transport: Control Plane or Data Plane?*
