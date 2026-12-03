# Video 022: Phishing – Spear Phishing, Whaling, Vishing, Smishing & BEC

**Video Link:** [▶️ Watch Video #022 on YouTube](https://www.youtube.com/watch?v=9SD6DRCKZFU&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=22)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 04 - Threat Actors, Vectors & Social Engineering|Day 04: Threat Actors, Vectors & Social Engineering]]  
**CompTIA Objective:** **2.2 Explain common threat vectors and attack surfaces / 2.4 Analyze indicators of social engineering.**

---

## 🎣 What is Phishing?

**Phishing** is a social engineering attack in which an adversary sends fraudulent communications appearing to originate from a reputable, trusted source in order to steal sensitive data (login credentials, credit card numbers, MFA tokens) or coerce the victim into installing malware.

```
                        ┌───────────────────────────────────────┐
                        │           PHISHING TAXONOMY           │
                        └───────────────────┬───────────────────┘
       ┌────────────────────┬───────────────┼───────────────┬────────────────────┐
       ▼                    ▼               ▼               ▼                    ▼
  [ EMAIL ]           [ TARGETED ]     [ VOICE ]         [ SMS ]           [ EXECUTIVE ]
  Bulk Phishing      Spear Phishing     Vishing          Smishing       Whaling & BEC
  (Wide net)         (Researched)      (Phone/VoIP)     (Text msgs)     (C-Suite / Wire)
```

---

## 📊 Master Phishing Variants Comparison

| Variant | Delivery Channel | Target Scope | Defining Characteristics & Exam Clues |
| :--- | :--- | :--- | :--- |
| **Standard (Bulk) Phishing** | Email | Broad / Untargeted (thousands of random recipients) | Generic greetings ("Dear Customer"), misspelled domains, mass spray hoping a small percentage clicks. |
| **Spear Phishing** | Email | **Targeted** (specific individual, department, or company) | Uses Open-Source Intelligence (OSINT) from LinkedIn/company websites to craft highly personalized, believable lures. |
| **Whaling** | Email | **High-Value Executives** (CEO, CFO, Board, General Counsel) | A specialized subset of spear phishing aimed at "big fish" who hold ultimate authority, financial approval, or strategic secrets. |
| **Vishing (Voice Phishing)** | Telephone / VoIP | Targeted or Broad | Uses spoofed Caller ID (e.g., "IT Help Desk" or "IRS"), urgency, or AI voice cloning to verbally extract passwords or MFA codes. |
| **Smishing (SMS Phishing)** | SMS / Text Messaging | Mobile Users | Short urgent texts ("Your package is held at customs—click here" or fake bank fraud alerts) exploiting tiny mobile browsers that hide URLs. |
| **Quishing (QR Code Phishing)** | Email / Flyers / Posters | Targeted or Broad | Embeds a malicious link inside a QR code image, bypassing email link-inspection filters and pushing victims onto unmanaged personal phones. |
| **Business Email Compromise (BEC)** | Email (often compromised or lookalike domain) | Finance, Accounting, HR, Payroll staff | Attacker impersonates a C-level executive or trusted vendor to trick employees into **wiring funds**, changing vendor ACH banking details, or sending W-2 tax forms. |

---

## 💸 Deep Dive: Business Email Compromise (BEC)

BEC is consistently ranked by the FBI IC3 as one of the **highest financial-loss cybercrimes globally**, even though it frequently involves **zero malware** and **zero malicious links**—making traditional antivirus and link scanners powerless against it.

### How a Classic BEC Attack Unfolds:
```
1. Reconnaissance:  Attacker studies LinkedIn & press releases (e.g., CEO traveling abroad,
                    company acquiring a startup, or recurring vendor billing cycle).
2. Preparation:     Attacker compromises an executive/vendor mailbox OR registers a
                    lookalike domain (e.g., acme-c0rp.com instead of acme-corp.com).
3. Execution:       Sends urgent email to Accounts Payable: "I'm boarding a flight—wire
                    $185,000 to our new acquisition escrow account before 3 PM. Keep quiet."
4. Payout:          Victim wires money to attacker-controlled mule account; funds vanish.
```

### Primary Defenses Against BEC:
- **Out-of-Band Verification:** Mandatory policy requiring finance staff to call the requester back on a **known, pre-verified phone number** (never the number inside the email!) before changing bank details or wiring funds.
- **Dual Control / Separation of Duties:** Requiring two separate managers to approve wire transfers above a monetary threshold.
- **Email Authentication (SPF, DKIM, DMARC):** Prevents attackers from spoofing the organization's exact domain name.
- **External Email Banners:** Automatically tagging incoming external emails with `[EXTERNAL SENDER]` to expose lookalike-domain impersonators.

---

## 🔬 Anatomy of a Phishing Email: Red Flags to Spot on the Exam

CompTIA SY0-701 often presents screenshots of emails or headers and asks you to spot indicators of phishing:

1. **Mismatched `From` vs. `Reply-To` Headers:** The display name reads `CEO John Smith <ceo@company.com>`, while the `Reply-To` or `Return-Path` header points to `j.smith.urgent@gmail.com`.
2. **Lookalike / Homograph Domains:** Subtle character swaps (`rnicrosoft.com`, `paypa1.com`, `compTIA-support.net`).
3. **Hyperlink Text vs. Actual Destination URL:** Visible anchor text says `https://login.microsoft.com`, while hovering reveals `http://secure-verify-auth.xyz/login`.
4. **Artificial Urgency & Fear:** "Your payroll direct deposit will be suspended in 30 minutes unless you re-authenticate immediately."
5. **Unexpected Attachments:** `.html`, `.iso`, `.zip`, `.xlsm` (macro-enabled), or fake voicemail `.htm` attachments designed to display a cloned Microsoft 365 login screen.

---

## 🛡️ Technical & Operational Phishing Defenses

- **Phishing-Resistant MFA (FIDO2 / WebAuthn / Passkeys):** Cryptographically binds authentication to the legitimate origin domain—even if a user is tricked onto an Adversary-in-the-Middle (AiTM) phishing proxy, the hardware key refuses to authenticate against the fake domain!
- **DMARC (`p=reject`):** Instructs receiving mail servers to drop spoofed emails that fail SPF and DKIM alignment checks.
- **Security Awareness Training & Phishing Simulations:** Regular simulated campaigns paired with a one-click "Report Phish" button so SOC teams can purge live lures across all mailboxes rapidly.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What is the difference between Spear Phishing and Whaling?* **Spear Phishing** targets a specific researched individual or group; **Whaling** specifically targets **high-level executives** (CEO, CFO).
2. *Which phishing variant occurs over voice calls?* **Vishing**; over text messages? **Smishing**.
3. *Why does BEC often bypass antivirus and link filters?* BEC emails frequently contain **plain text only**—no attachments and no malicious URLs—relying purely on authority and urgency.
4. *What is the #1 procedural defense against BEC wire fraud?* **Out-of-band verification** (calling a known verified number) and **dual approval**.
5. *What MFA standard stops real-time credential harvesting phishing proxies?* **FIDO2 / WebAuthn** (origin-bound cryptographic authentication).
