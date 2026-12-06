# Day 04: Threat Actors, Vectors & Social Engineering

**Navigation:** [[Day 03 - Cryptography, PKI, Certificates & Key Exchange|◀ Previous Day]] | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | [[Day 05 - Memory, Software & System Vulnerabilities|Next Day ▶]]  
**Exam Alignment:** Domain 2: Threats, Vulnerabilities & Mitigations • CompTIA Objectives: **2.1 Threat Actors, 2.2 Threat Vectors & Attack Surfaces, and 2.4 Social Engineering**

---

## 🎯 Day 04 Goals & Overview
Welcome to **Domain 2 (22% of the Exam)**! Day 04 lays the adversary foundation for the entire threat landscape. You will learn how to profile threat actors by origin, funding, sophistication, and motivation; distinguish threat vectors from attack surfaces; trace upstream supply chain compromises; and dissect every major social engineering technique—from Spear Phishing, Whaling, and Business Email Compromise (BEC) to Pretexting, Typosquatting, Watering Hole attacks, Cialdini's 6 psychological triggers, and Disinformation campaigns.

- [x] Watch today's assigned Professor Messer YouTube modules (Videos #020 through #025).
- [x] Review each video's dedicated deep-dive study note in `Day 04 - Deep Dives/`.
- [x] Read and annotate the core Domain 2 vault notes:
  - [[02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.1 - Threat Actors & Motivations|2.1 Threat Actors & Motivations]]
  - [[02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.2 - Threat Vectors & Attack Surfaces|2.2 Threat Vectors & Attack Surfaces]]
- [x] Import and drill today's expanded Anki flashcard deck: `Anki Decks/Daily Decks/Day04_Threat_Actors_Vectors__Social_Engineering.tsv` (61 cards).
- [x] Complete the self-check recall challenge at the bottom of this note.

---

## 📺 Professor Messer Video Modules & Detailed Study Notes

Each video below links directly to its **YouTube stream** (preserving course playlist order) and its corresponding **in-depth study note**:

| Video # | Title & Topic | Watch Video | In-Depth Module Note | Core Focus |
| :---: | :--- | :---: | :--- | :--- |
| **020** | **Threat Actors (2.1)** | [▶️ YouTube](https://www.youtube.com/watch?v=6xUH0t6ugIM&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=20) | [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 020 - Threat Actors - APTs, Organized Crime, Insiders & Motivations\|Video 020 Study Guide]] | Nation-State/APT, Organized Crime, Insider Threats, Hacktivists, Script Kiddies, Competitors, Shadow IT, and actor motivations. |
| **021** | **Common Threat Vectors (2.2)** | [▶️ YouTube](https://www.youtube.com/watch?v=4lAbGpTDZ18&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=21) | [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 021 - Common Threat Vectors - Attack Surfaces, Supply Chain & Shadow IT\|Video 021 Study Guide]] | Threat Vector vs Attack Surface, Message/File/Image vectors, BadUSB, EOL systems, open ports, default creds, Supply Chain (MSPs/Vendors). |
| **022** | **Phishing (2.2 / 2.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=9SD6DRCKZFU&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=22) | [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 022 - Phishing - Spear Phishing, Whaling, Vishing, Smishing & BEC\|Video 022 Study Guide]] | Bulk vs Spear Phishing, Whaling, Vishing, Smishing, Quishing, BEC wire fraud, email header red flags, FIDO2 & out-of-band verification. |
| **023** | **Impersonation (2.2 / 2.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=X3yoNAVuKwA&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=23) | [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 023 - Impersonation - Pretexting, Brand Spoofing & Typosquatting\|Video 023 Study Guide]] | Impersonation vs Pretexting, Brand Spoofing, Typosquatting, Homograph (IDN) attacks, Subdomain spoofing, Tailgating vs Piggybacking. |
| **024** | **Watering Hole Attacks (2.2 / 2.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=z413PV6l_Ys&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=24) | [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 024 - Watering Hole Attacks - Reconnaissance, Compromise & Drive-By Delivery\|Video 024 Study Guide]] | 4-stage kill chain, targeting third-party sites, IP-based stealth filtering, bypassing email gateways, browser patching & RBI defenses. |
| **025** | **Other Social Engineering Attacks (2.2 / 2.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=akoDmeV3LQo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=25) | [[00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 025 - Other Social Engineering - Cialdini Principles, Baiting & Misinformation\|Video 025 Study Guide]] | Cialdini's 6 triggers (Authority, Intimidation, Consensus, Scarcity, Familiarity, Trust/Urgency), Baiting, Quid Pro Quo, Misinformation vs Disinformation. |

---

## 🧠 High-Yield Concept Synthesis

### 1. Threat Actor Quick Comparison Matrix

| Threat Actor | Origin | Funding & Sophistication | Primary Motivation | Exam Signature |
| :--- | :--- | :--- | :--- | :--- |
| **Nation-State / APT** | External | Massive / Extreme | Espionage, geopolitical advantage, war | Zero-days, stealthy multi-year dwell time, critical infrastructure. |
| **Organized Crime** | External | High / High | **Financial gain** | Ransomware, banking Trojans, BEC, dark web extortion. |
| **Insider Threat** | **Internal** | Low / Varies | Revenge, bribery, or **accident/negligence** | Already holds valid credentials; bypasses perimeter firewalls. |
| **Hacktivist** | External | Low–Mod / Moderate | Political, social, or environmental ideology | Website defacement, DDoS, public data leaks. |
| **Script Kiddie** | External | Very Low / Very Low | Curiosity, notoriety, chaos | Downloaded public exploit tools and automated scanners. |
| **Competitors** | External | Mod–High / Mod–High | Commercial advantage / IP theft | Stealing R&D blueprints, pricing models, customer databases. |
| **Shadow IT** | **Internal** | Dept. budget / Low–Mod | Convenience / bypassing slow IT | Unsanctioned SaaS or hardware creating unmonitored blind spots. |

---

### 2. Threat Vector vs. Attack Surface & Supply Chain

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  ATTACK SURFACE = Total sum of all reachable entry points & vulnerabilities  │
│  THREAT VECTOR  = The specific pathway or mechanism used to deliver a strike │
└──────────────────────────────────────────────────────────────────────────────┘
                                       │
       ┌───────────────────────────────┼───────────────────────────────┐
       ▼                               ▼                               ▼
[ Direct Technical ]            [ Supply Chain ]                [ Human Surface ]
• Email / SMS / IM              • Compromised MSP RMM           • Phishing / BEC
• Open Ports / Default Creds    • Poisoned Software Update      • Pretexting / Baiting
• Unpatched / EOL Systems       • Tampered Hardware Chips       • Watering Hole Sites
• BadUSB (HID Keyboard)
```

- **Supply Chain Multiplier:** Compromising one **Managed Service Provider (MSP)** or software build pipeline (e.g., SolarWinds) grants trusted downstream access to hundreds of client organizations simultaneously.
- **Unsupported (EOL) Systems:** Cannot be patched; must be secured using **compensating controls** like strict VLAN segmentation or air-gapping.

---

### 3. Phishing & Domain Deception Quick Reference

| Attack Type | Channel / Mechanism | Key Exam Indicator |
| :--- | :--- | :--- |
| **Spear Phishing** | Targeted Email | Personalized using OSINT (LinkedIn, org chart) for a specific person/team. |
| **Whaling** | Executive Email | Spear phishing aimed strictly at C-suite executives (CEO, CFO). |
| **Vishing / Smishing / Quishing** | Phone / SMS / QR Code | Voice calls with spoofed Caller ID; urgent SMS links; QR codes bypassing URL scanners. |
| **Business Email Compromise (BEC)** | Executive / Vendor Email | Plain-text urgent wire transfer or ACH change request; **zero malware/links**; stopped by **out-of-band phone verification**. |
| **Typosquatting / Homograph** | Deceptive Domains | Misspelled URLs (`exampel.com`) or visually identical Unicode characters (`xn--...` Punycode). |
| **Watering Hole** | Compromised 3rd-Party Site | Infects a niche website routinely visited by target employees; filters by corporate IP to stay stealthy. |

---

### 4. Psychological Principles & Other Social Engineering

```
                  ┌──────────────────────────────────────────┐
                  │   CIALDINI'S PSYCHOLOGICAL TRIGGERS      │
                  └────────────────────┬─────────────────────┘
     ┌──────────────────┬──────────────┴──────────────┬──────────────────┐
     ▼                  ▼                             ▼                  ▼
[ Authority ]     [ Intimidation ]             [ Consensus ]       [ Scarcity ]
"CFO order"      "You'll be fired"            "Everyone complied"  "Only 3 left!"
                                       │
                        ┌──────────────┴──────────────┐
                        ▼                             ▼
                [ Familiarity / Liking ]       [ Trust & Urgency ]
                "Shared alma mater/rapport"    "Account locks in 10 mins!"
```

- **Baiting vs. Quid Pro Quo:** **Baiting** uses a curiosity/greed lure (infected USB labeled `"Payroll"` in parking lot); **Quid Pro Quo** promises a service or IT fix in exchange for credentials.
- **Misinformation vs. Disinformation:** **Misinformation** is false info spread **unintentionally**; **Disinformation** is false info deliberately fabricated to deceive or run **Influence Campaigns**.
- **Tailgating vs. Piggybacking:** **Tailgating** slips through a secure door **without consent**; **Piggybacking** enters **with consent** (often tricked via impersonation).
- **Observational Defenses:** **Privacy screens** defeat Shoulder Surfing; **cross-cut shredding** and Clean Desk Policies defeat Dumpster Diving.

---

## 🗃️ Today's Anki Flashcard Deck
- **File:** `Anki Decks/Daily Decks/Day04_Threat_Actors_Vectors__Social_Engineering.tsv`
- **Card Count:** 61 high-yield cards
- **Anki Tag Filter:** `tag:SY0-701::Day04`

### Sample Flashcards Preview:
1. *What are the seven primary threat actor categories tested in CompTIA Security+ SY0-701?*
2. *What is the difference between a Threat Vector and an Attack Surface?*
3. *Why are Managed Service Providers (MSPs) high-value targets in supply chain attacks?*
4. *What is the most effective procedural defense against Business Email Compromise (BEC) wire fraud?*
5. *Why do attackers filter visitor IP addresses in a sophisticated Watering Hole attack?*
6. *What is the difference between Misinformation and Disinformation?*

---

## 🧠 End-of-Day Knowledge Challenge
Before moving to Day 05, test your mastery on these exam-style scenarios:
1. *An accounts payable clerk receives a plain-text email appearing to be from the CFO traveling overseas, demanding an urgent \$120,000 wire transfer to a new acquisition vendor before 4 PM. No links or attachments are included. What attack is this, which psychological triggers are abused, and what is the #1 procedural defense?*
2. *Aerospace engineers at a heavily defended contractor become infected after visiting an independent aviation trade journal they read every morning. Regular visitors to the site are unaffected. What attack occurred, and how did it bypass the company's Secure Email Gateway?*
3. *A marketing department signs up for an unapproved cloud file-sharing app using a corporate credit card to speed up collaboration with external agencies. Which threat actor category does this represent, and why does it enlarge the attack surface?*
4. *An employee inspects a suspicious link reading `https://login.microsoft.com.verify-session.ru/auth`. What technique is being used, and which domain actually receives the credentials?*
5. *A visitor wearing a contractor uniform carries two heavy boxes to a badge-controlled entrance, and a polite employee holds the door open for them without verifying their badge. Is this Tailgating or Piggybacking?*
6. *A legacy manufacturing controller runs an unsupported End-of-Life OS that cannot be patched or replaced for 18 months. What type of control should the security architect deploy to reduce risk?*
