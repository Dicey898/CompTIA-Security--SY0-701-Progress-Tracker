# Video 020: Threat Actors – APTs, Organized Crime, Insiders & Motivations

**Video Link:** [▶️ Watch Video #020 on YouTube](https://www.youtube.com/watch?v=6xUH0t6ugIM&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=20)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 04 - Threat Actors, Vectors & Social Engineering|Day 04: Threat Actors, Vectors & Social Engineering]]  
**CompTIA Objective:** **2.1 Compare and contrast common threat actors and motivations.**

---

## 🎯 What is a Threat Actor?

A **threat actor** (or adversary) is any individual, group, or entity responsible for an event or incident that impacts—or has the potential to impact—the confidentiality, integrity, or availability (CIA) of an organization's assets.

CompTIA SY0-701 evaluates threat actors across **three core analytical attributes**:
1. **Internal vs. External:** Does the actor already possess authorized logical/physical access inside the perimeter?
2. **Resources & Funding:** Are they self-funded, backed by a sovereign government budget, or using free open-source tools?
3. **Level of Sophistication & Capability:** Can they discover and weaponize zero-day exploits and custom implants, or do they rely on off-the-shelf scripts?

```
                        ┌───────────────────────────────────────┐
                        │        THREAT ACTOR SPECTRUM          │
                        └───────────────────┬───────────────────┘
          ┌─────────────────────────────────┼─────────────────────────────────┐
          ▼                                 ▼                                 ▼
   [ LOW SOPHISTICATION ]          [ MODERATE / VARIABLE ]          [ EXTREME SOPHISTICATION ]
   • Unskilled Attackers           • Hacktivists                    • Nation-State / APTs
     (Script Kiddies)              • Insider Threats (varies)       • Organized Crime Syndicates
   • Shadow IT (unintentional)     • Competitors                    • Custom zero-days & stealth
```

---

## 🕵️ Comprehensive Threat Actor Profiles

| Threat Actor | Origin | Funding / Resources | Sophistication | Primary Motivations | Typical Tactics & Targets |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Nation-State / APT** | External | Massive (Government / Military budgets) | Extremely High | Geopolitical advantage, cyber espionage, war, critical infrastructure disruption. | Zero-day exploits, custom rootkits, supply chain compromises, long-term stealth ("dwell time"). |
| **Organized Crime** | External | High (Self-funded via illicit profits) | High | Direct **financial gain** and extortion. | Ransomware-as-a-Service (RaaS), banking Trojans, Business Email Compromise (BEC), dark web data auctions. |
| **Insider Threat** | **Internal** | Low (Abuses existing legitimate access) | Varies (Low to High) | Revenge/grievance, financial bribery, ideological leaks, or pure **negligence/accident**. | Stealing source code/customer DBs, sabotaging backups, bypassing perimeter defenses using valid credentials. |
| **Hacktivist** | External | Low to Moderate | Moderate | Political, ideological, social, or environmental activism. | Website defacement, Distributed Denial of Service (DDoS), doxxing, leaking embarrassing internal emails. |
| **Unskilled Attacker (Script Kiddie)** | External | Very Low (Free/public tools) | Very Low | Curiosity, notoriety, chaos, bragging rights. | Automated vulnerability scanners, downloaded exploit kits, off-the-shelf DDoS booter services. |
| **Competitors** | External | Moderate to High (Corporate funds) | Moderate to High | Commercial advantage, corporate espionage, intellectual property (IP) theft. | Stealing product roadmaps, R&D blueprints, pricing tables, and customer lists. |
| **Shadow IT** | **Internal** | Departmental budgets | Low to Moderate | Convenience, bypassing slow IT procurement, productivity workarounds. | Deploying unapproved SaaS apps, unsanctioned Wi-Fi APs, or personal cloud storage—creating unmonitored blind spots. |

---

## 🔍 High-Yield Threat Actor Deep Dives

### 1. Nation-State Actors & Advanced Persistent Threats (APTs)
- **Advanced:** Capable of engineering custom malware, hardware implants, and chaining multiple zero-day vulnerabilities.
- **Persistent:** Rather than smashing and grabbing, APTs maintain quiet, long-term access (months or years) inside target networks to continuously exfiltrate intelligence or pre-position disruptive payloads.
- **Threat Focus:** Power grids, defense contractors, telecom providers, election infrastructure, and diplomatic networks.

### 2. Insider Threats (Malicious vs. Unintentional)
Why are insiders considered one of the hardest threats to defend against?
- **Pre-Authenticated Access:** Perimeter firewalls, VPN gateways, and external IDS do not block an employee logging in with valid credentials and a valid badge.
- **Knowledge of Architecture:** Insiders already know where crown-jewel databases live, how backups run, and which monitoring blind spots exist.
- **Two Subtypes:**
  - *Malicious Insider:* Disgruntled employee, bribed administrator, or planted corporate spy acting intentionally.
  - *Unintentional (Negligent) Insider:* Well-meaning employee who falls for phishing, misconfigures an S3 bucket, or loses an unencrypted USB drive.

### 3. Shadow IT as an Internal Threat Source
- **Definition:** Hardware, software, or cloud services adopted by employees or business units **without explicit IT or security team approval**.
- **Risk Profile:** Because security teams do not know these assets exist, they are excluded from vulnerability scanning, patch management, MFA enforcement, Data Loss Prevention (DLP), and SIEM logging.

---

## 🧠 Threat Actor Motivations Matrix

CompTIA SY0-701 explicitly lists **motivations** you must map to scenario questions:

```
┌──────────────────────────────────┬──────────────────────────────────────────────────────────┐
│ Motivation Category              │ Exam Scenario Indicator                                  │
├──────────────────────────────────┼──────────────────────────────────────────────────────────┤
│ Data Exfiltration                │ Silently copying R&D blueprints, PII, or classified files│
│ Espionage                        │ Long-term intelligence gathering on rivals or states     │
│ Service Disruption               │ Taking down websites/power grids via DDoS or wipers      │
│ Blackmail / Extortion            │ Double-extortion ransomware threatening public data leaks│
│ Financial Gain                   │ Wire transfer fraud, crypto theft, dark web data sales   │
│ Philosophical / Political Beliefs│ Hacktivists protesting corporate or government policies  │
│ Ethical                          │ Authorized white-hat researchers disclosing bugs         │
│ Revenge                          │ Terminated admin triggering a logic bomb on servers      │
│ Disruption / Chaos               │ Attackers causing arbitrary damage with no clear profit  │
│ War                              │ Kinetic + cyber attacks targeting adversary military/grid│
└──────────────────────────────────┴──────────────────────────────────────────────────────────┘
```

> [!IMPORTANT]
> **Exam Trap — Financial Gain vs. Espionage:**
> If a scenario describes a group deploying ransomware to demand \$2 million in Bitcoin, choose **Organized Crime** (Financial Gain). If a scenario describes a stealthy actor dwelling inside a defense contractor for 14 months exfiltrating fighter jet blueprints using custom zero-days, choose **Nation-State / APT** (Espionage).

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What are the three attributes used to classify threat actors?* **Internal/External**, **Resources/Funding**, and **Level of Sophistication/Capability**.
2. *Why are Insider Threats uniquely dangerous?* They already hold **authorized credentials and internal access**, bypassing perimeter defenses.
3. *What differentiates an APT from Organized Crime?* **APTs** are state-sponsored and seek long-term espionage or geopolitical disruption; **Organized Crime** is profit-driven (ransomware, fraud).
4. *What is Shadow IT?* Unapproved software, cloud apps, or hardware deployed by users outside IT oversight, creating unmonitored attack surfaces.
5. *What motivates a Hacktivist?* **Political, social, or ideological beliefs** rather than direct financial profit.
