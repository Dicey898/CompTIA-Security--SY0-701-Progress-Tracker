# Video 025: Other Social Engineering – Cialdini Principles, Baiting & Misinformation

**Video Link:** [▶️ Watch Video #025 on YouTube](https://www.youtube.com/watch?v=akoDmeV3LQo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=25)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 04 - Threat Actors, Vectors & Social Engineering|Day 04: Threat Actors, Vectors & Social Engineering]]  
**CompTIA Objective:** **2.2 Explain common threat vectors and attack surfaces / 2.4 Analyze indicators of social engineering.**

---

## 🧠 Why Social Engineering Works: The 6 Principles of Influence

Social engineering hacks **human psychology** rather than software code. CompTIA SY0-701 tests six classic psychological triggers (derived from Robert Cialdini's principles of influence) that attackers exploit to override rational security skepticism:

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                 PSYCHOLOGICAL TRIGGERS OF SOCIAL ENGINEERING                 │
├───────────────────────┬──────────────────────────────────────────────────────┤
│ 1. AUTHORITY          │ Exploits human obedience to titles, uniforms, or     │
│                       │ rank (e.g., "This is the CFO—process this wire now").│
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 2. INTIMIDATION       │ Uses fear, threats of termination, legal action, or  │
│                       │ aggressive anger to bully victims into compliance.   │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 3. CONSENSUS /        │ Leverages herd mentality: "Everyone else in Finance  │
│    SOCIAL PROOF       │ already verified their login—you're the last one."   │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 4. SCARCITY           │ Creates fear of missing out (FOMO) via limited supply│
│                       │ ("Only 3 free gift cards left—claim yours now!").    │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 5. FAMILIARITY /      │ Builds rapport, flattery, or shared interests so the │
│    LIKING             │ victim lowers defenses because they like the actor.  │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 6. TRUST & URGENCY    │ Exploits pre-existing relationships (Trust) and tight│
│                       │ deadlines (Urgency: "Account locks in 10 minutes!")  │
│                       │ to prevent victims from pausing to verify.           │
└───────────────────────┴──────────────────────────────────────────────────────┘
```

> [!TIP]
> **Exam Matching Strategy:**
> - *"Do this or I will report you to your VP!"* → **Intimidation** (+ **Authority**).
> - *"Act within 15 minutes or lose access forever!"* → **Urgency**.
> - *"Only 5 VIP passes remain!"* → **Scarcity**.
> - *"All the other branch managers already sent me the file."* → **Consensus / Social Proof**.
> - *"Hey, I saw we both went to State University—quick favor..."* → **Familiarity / Liking**.

---

## 🪤 Baiting, Quid Pro Quo & Hoaxes

### 1. Baiting
- **Mechanism:** Luring a victim with a **physical or digital enticement** (curiosity or greed) that delivers malware upon interaction.
- **Physical Example:** Scattering infected USB flash drives labeled `"2026 Executive Bonus Schedule"` or `"Layoff List"` in a company parking lot or breakroom. Curious employees plug the USB into a corporate workstation, triggering malware or BadUSB execution.
- **Digital Example:** Offering free pirated movies, cracked software licenses, or free gift cards that bundle info-stealing Trojans.

### 2. Quid Pro Quo ("Something for Something")
- **Mechanism:** Attacker promises a **service, favor, or benefit** in exchange for sensitive information or access.
- **Classic Exam Example:** An attacker cold-calls employees posing as IT support offering a "free software upgrade" or "fixing a reported slow laptop issue"—asking the user to temporarily disable antivirus or read out their password/MFA code so the "tech" can fix it.

### 3. Hoaxes
- **Mechanism:** Fabricated warnings or false stories circulated to cause panic, waste IT resources, or trick users into weakening their own security.
- **Classic Example:** Chain emails warning *"A critical virus named `sys32.dll` is on your PC—delete it immediately and forward this to 10 coworkers!"* (tricking users into deleting vital OS files or flooding email servers).

---

## 📰 Misinformation vs. Disinformation & Influence Campaigns

CompTIA SY0-701 specifically highlights information warfare and public manipulation as modern social engineering threats:

| Term | Intent | Definition & Example |
| :--- | :--- | :--- |
| **Misinformation** | **Unintentional** (Mistake / Ignorance) | False or inaccurate information shared **without malicious intent to deceive** (e.g., an employee mistakenly forwarding an outdated phishing hoax believing it's a real IT alert). |
| **Disinformation** | **Intentional** (Deliberate Deception) | Deliberately fabricated false information created and spread to **deceive, manipulate public opinion, crash a stock price, or destabilize organizations/elections**. |
| **Influence Campaigns** | Coordinated Strategic Manipulation | Organized multi-channel disinformation operations using bot farms, deepfakes, and fake personas to sway public sentiment, damage brand reputation, or sow political division. |

---

## 👀 Physical & Observational Social Engineering

| Technique | How It Works | Primary Countermeasure |
| :--- | :--- | :--- |
| **Shoulder Surfing** | Directly observing a victim's screen, keyboard, or PIN entry from nearby or via binoculars/cameras. | **Privacy screens (filters)**, angled workstation layouts, biometric/passkey login. |
| **Dumpster Diving** | Sifting through physical trash bins for printed passwords, org charts, invoices, or unshredded PII. | **Cross-cut shredding**, locked burn/shred bins, **Clean Desk Policy**. |
| **Invoice Scams** | Submitting fraudulent or altered vendor invoices (often slightly below audit thresholds) hoping Accounts Payable pays them automatically. | Three-way invoice matching (PO + Receipt + Invoice), out-of-band vendor verification. |
| **Elicitation** | Subtle, seemingly innocent conversation (e.g., at a trade show bar) designed to extract confidential info without the target realizing they were interrogated. | Security awareness training on Operational Security (OPSEC) outside the office. |

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What is the difference between Misinformation and Disinformation?* **Misinformation** is false info spread **unintentionally**; **Disinformation** is false info spread **deliberately to deceive**.
2. *What attack leaves infected USB drives in a parking lot labeled "Payroll"?* **Baiting**.
3. *What attack offers a fake IT fix or reward in exchange for credentials?* **Quid Pro Quo**.
4. *Which influence principle is abused when an attacker says "All other managers already approved this"?* **Consensus / Social Proof**.
5. *What physical control specifically mitigates Dumpster Diving?* **Cross-cut shredders** and locked document destruction bins; what mitigates Shoulder Surfing? **Privacy screens**.
