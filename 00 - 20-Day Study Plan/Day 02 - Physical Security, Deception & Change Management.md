# Day 02: Physical Security, Deception & Change Management

**Navigation:** [[Day 01 - Security Controls, CIA Triad & Zero Trust|◀ Previous Day]] | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | [[Day 03 - Cryptography, PKI, Certificates & Key Exchange|Next Day ▶]]  
**Exam Alignment:** Domain 1: General Security Concepts • CompTIA Objectives: **1.2 Physical Security & 1.3 Change Management**

---

## 🎯 Day 02 Goals & Overview
Welcome to Day 02 of your CompTIA Security+ (SY0-701) study plan! Today focuses on the physical and operational boundaries of enterprise security. You will master the multi-layered defense-in-depth model for physical facilities, active deception mechanisms that divert and trap attackers, and both procedural and technical change management pipelines that safeguard systems against unauthorized modifications and outages.

- [ ] Watch today's assigned Professor Messer YouTube modules (Videos #008 through #011).
- [ ] Review each video's dedicated deep-dive study note in `Day 02 - Deep Dives/`.
- [ ] Read and annotate the core Domain 1 vault notes:
  - [[01 - Domain 1 - General Security Concepts/1.2 - Fundamental Security Concepts & Zero Trust|1.2 Fundamental Security Concepts & Zero Trust]]
  - [[01 - Domain 1 - General Security Concepts/1.3 - Change Management & Security Impact|1.3 Change Management & Security Impact]]
- [ ] Import and drill today's expanded Anki flashcard deck: `Anki Decks/Daily Decks/Day02_Physical_Security_Deception__Change_Management.tsv` (33 cards).
- [ ] Complete the self-check recall challenge at the bottom of this note.

---

## 📺 Professor Messer Video Modules & Detailed Study Notes

Each video below links directly to its **YouTube stream** (preserving course playlist order) and its corresponding **in-depth study note**:

| Video # | Title & Topic | Watch Video | In-Depth Module Note | Core Focus |
| :---: | :--- | :---: | :--- | :--- |
| **008** | **Physical Security (1.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=YtT8q2mUM9c&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=8) | [[00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 008 - Physical Security - Barriers, Access Control & Surveillance\|Video 008 Study Guide]] | Bollards, fences, access control vestibules (mantraps), turnstiles, video surveillance, Faraday cages, air gaps, HVAC humidity. |
| **009** | **Deception and Disruption (1.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=X_qfMVty4ts&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=9) | [[00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 009 - Deception and Disruption - Honeypots, Honeytokens & Sinkholes\|Video 009 Study Guide]] | Honeypots (low vs high interaction), honeynets, honeytokens, honeyfiles, DNS sinkholing, low false positive rate. |
| **010** | **Change Management (1.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=48wRbMdHFVI&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=10) | [[00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 010 - Change Management - RFCs, CAB & Impact Analysis\|Video 010 Study Guide]] | RFC components, risk/impact analysis, CAB vs ECAB roles, Standard vs Normal vs Emergency changes, mandatory rollback plan. |
| **011** | **Technical Change Management (1.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=H9TYNjcpl-0&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=11) | [[00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 011 - Technical Change Management - Version Control, CI-CD & Backout Plans\|Video 011 Study Guide]] | Git commit signing, CI/CD security gates (SAST vs DAST), Blue/Green vs Canary deployments, IaC, configuration drift, test data masking. |

---

## 🧠 High-Yield Concept Synthesis

### 1. Multi-Layered Physical Security Model

CompTIA questions evaluate physical controls based on concentric rings of defense:

```
[ Outer Perimeter ] ──► [ Building Entrance ] ──► [ Secure Rooms ] ──► [ Physical Hardware ]
• Fencing & Lighting     • Security Guards        • Biometric Doors     • Locking Server Racks
• Anti-ram Bollards      • Visitor Sign-in Logs   • Badge Readers       • Kensington Cable Locks
• Perimeter CCTV         • Access Vestibules      • Two-Person Custody  • Safe / Faraday Shield
```

- **Access Control Vestibule (Mantrap):** Two interlocking doors where the second door will not open until the first door closes and authentication succeeds. Directly prevents **tailgating** and **piggybacking**.
- **Fail-Safe vs. Fail-Secure Locks:**
  - **Fail-Safe:** Doors unlock automatically during power loss (prioritizes human life/evacuation).
  - **Fail-Secure:** Doors remain locked during power loss (prioritizes data confidentiality and hardware containment).
- **Environmental Safety:** Optimal server room humidity is **40% to 60%** (under 40% generates static ESD; over 60% causes hardware condensation and corrosion).

---

### 2. Deception and Disruption Quick Reference

| Defense Technology | Decoy Asset | Purpose & Detection Mechanism |
| :--- | :--- | :--- |
| **Honeypot** | Sacrificial Server | Attracts, isolates, and logs attacker activity with zero false positives. |
| **Honeynet** | Entire Decoy Subnet | Simulates complex enterprise networks to observe lateral movement. |
| **Honeytoken** | Bogus Data / Credential | Dummy API key or fake database record; alerts instantly if accessed. |
| **Honeyfile** | Decoy Document | Planted sensitive document (e.g. `passwords.xlsx`) with embedded canary beacon. |
| **DNS Sinkhole** | Controlled DNS Resolver | Returns false IP for malicious domains to sever malware C2 connections. |

---

### 3. Procedural Change Management Framework

```
[ Request for Change (RFC) ] ──► [ CAB Review & Impact Analysis ] ──► [ Sandbox Testing ]
         │                                                                    │
         ▼                                                                    ▼
[ Scheduled Maintenance Window ] ◄────────────────────────────────────────────┘
         │
         ├───► Success: Complete Deployment & Post-Implementation Review (PIR)
         │
         └───► Failure / Delay: Execute Mandatory Rollback (Backout) Plan
```

- **Standard Change:** Low-risk, routine, pre-approved (e.g., monthly OS workstation patches).
- **Normal Change:** Requires complete RFC documentation, impact assessment, and full CAB review.
- **Emergency Change:** Immediate resolution for critical zero-days or system outages; approved by the **Emergency CAB (ECAB)** with retrospective documentation.
- **Rollback Plan:** Mandatory component defining tested steps and a "point of no return" cut-off time to abort and restore original baselines.

---

### 4. Technical Change Management & CI/CD Pipelines

- **Blue/Green Deployment:** Two identical environments (Blue active, Green updated); router instantly shifts 100% of traffic, enabling near-instant rollback if issues arise.
- **Canary Deployment:** Rolls out updates to a small percentage of real users (e.g., 5%) while monitoring telemetry before expanding to 100%.
- **Infrastructure as Code (IaC):** Declarative configuration scripts (Terraform, Ansible) that prevent **Configuration Drift** by enforcing baseline compliance.
- **SAST vs. DAST in CI/CD:**
  - **SAST (Static Analysis):** "White-box" testing of uncompiled source code for vulnerabilities.
  - **DAST (Dynamic Analysis):** "Black-box" testing of the running application from an external attacker perspective.
- **Test Data Sanitization:** Production customer PII must **always** be masked, tokenized, or replaced with synthetic data before use in development or test environments.

---

## 🗃️ Today's Anki Flashcard Deck
- **File:** `Anki Decks/Daily Decks/Day02_Physical_Security_Deception__Change_Management.tsv`
- **Card Count:** 33 high-yield cards (single-phrase answers & clean enumeration lists)
- **Anki Tag Filter:** `tag:SY0-701::Day02`

### Key Flashcards to Master:
1. *What physical security control prevents tailgating or piggybacking into a secure facility?*
2. *What is an Air Gap in security architecture?*
3. *What are the four primary deception technologies used in cybersecurity defense?*
4. *What is DNS Sinkholing?*
5. *What are the three recognized types of changes in enterprise Change Management?*
6. *What is the difference between Blue/Green Deployment and Canary Deployment?*
7. *What is Configuration Drift in technical systems?*

---

## 🧠 End-of-Day Knowledge Challenge
Before proceeding to Day 03, verify you can answer these five exam-style questions from memory:
1. *Under what building conditions should an electronic access door be designed to operate in a fail-safe vs. fail-secure mode?*
2. *Why do honeytokens produce virtually zero false positive alerts compared to traditional SIEM correlation rules?*
3. *What is the specific role of the Emergency Change Advisory Board (ECAB), and what happens to the standard paperwork?*
4. *How does Infrastructure as Code (IaC) detect and remediate configuration drift automatically?*
5. *Why is using real production databases in development sandboxes a major security and compliance violation?*
