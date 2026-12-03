# Video 023: Impersonation – Pretexting, Brand Spoofing & Typosquatting

**Video Link:** [▶️ Watch Video #023 on YouTube](https://www.youtube.com/watch?v=X3yoNAVuKwA&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=23)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 04 - Threat Actors, Vectors & Social Engineering|Day 04: Threat Actors, Vectors & Social Engineering]]  
**CompTIA Objective:** **2.2 Explain common threat vectors and attack surfaces / 2.4 Analyze indicators of social engineering.**

---

## 🎭 What is Impersonation in Social Engineering?

**Impersonation** occurs when an adversary assumes the identity of another person, role, authority figure, or trusted organization to manipulate a target into granting physical access, divulging credentials, or executing unauthorized actions.

Impersonation operates across **three domains**:
1. **In-Person / Physical Impersonation:** Wearing a fake HVAC technician uniform, carrying a clipboard, or posing as a delivery driver to walk past reception.
2. **Digital / Brand Impersonation:** Cloning corporate login portals, spoofing executive email profiles, or registering deceptive lookalike domains.
3. **Telephonic / Voice Impersonation:** Calling the IT help desk pretending to be a stressed VP who forgot their password right before a board meeting.

---

## 📜 Pretexting (The Fabricated Backstory)

**Pretexting** is the creation of a **fabricated, believable scenario (a pretext)** designed to engage a target, establish trust, and extract sensitive data or compel an action the victim would normally refuse.

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                         THE PRETEXTING LIFECYCLE                             │
├──────────────────────────────────────────────────────────────────────────────┤
│  1. OSINT Gathering:  Attacker scrapes LinkedIn, org charts, vendor names,   │
│                       internal jargon, and employee travel schedules.        │
│  2. Script Crafting:  Builds a credible persona (e.g., "External PCI Auditor"│
│                       or "New HR Payroll Coordinator verifying direct deposit").│
│  3. Engagement:       Contacts target via phone/email/in-person using        │
│                       specific internal names to trigger Familiarity & Trust.│
│  4. Extraction:       Convinces target to reset a password, bypass MFA,      │
│                       badge them into a server room, or export PII.          │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Impersonation vs. Pretexting (Subtle Exam Distinction)
- **Impersonation:** *Who* the attacker pretends to be (e.g., pretending to be an IT support tech or fire inspector).
- **Pretexting:** The *elaborate invented story/scenario* built around that persona to justify the unusual request (e.g., *"We're doing an emergency firewall migration for Building B tonight and need your VPN token to test routing"*). In practice, attackers almost always combine both.

---

## 🏷️ Brand Impersonation & Spoofing

**Brand Impersonation** abuses the public trust users place in well-known brands (Microsoft, DocuSign, FedEx, PayPal, local banks) to lower skepticism:
- **Cloned Login Portals:** Pixel-perfect replicas of Microsoft 365, Okta, or Google Workspace sign-in pages used to harvest credentials and session cookies.
- **Fake Tech Support Pop-ups:** Browser alerts claiming "Microsoft Defender detected a severe Trojan—call 1-800-XXX-XXXX immediately," tricking victims into installing remote access tools (AnyDesk, TeamViewer).
- **Social Media Brand Spoofing:** Fake customer-support Twitter/X or Facebook accounts replying to frustrated customers who complain publicly about a bank or airline, sending them to a fake "refund verification" form.

---

## ⌨️ Typosquatting, Combosquatting & Homograph Attacks

Attackers register deceptive domains to catch mistyped URLs or visually fool hurried readers in emails and browsers:

| Domain Deception Type | How It Works | Concrete Example (Target: `example.com`) | Primary Defense |
| :--- | :--- | :--- | :--- |
| **Typosquatting (URL Hijacking)** | Registers common keyboard misspellings, dropped letters, or swapped characters. | `exampel.com`, `exmple.com`, `exampke.com`, `example.co` | Defensive domain registration, DNS filtering, bookmarking critical portals. |
| **Combosquatting** | Combines the legitimate brand name with plausible security/support keywords. | `example-security-login.com`, `verify-example.net` | Domain monitoring services, DMARC, employee URL inspection training. |
| **Homograph (IDN) Attack** | Uses visually identical Unicode characters from different alphabets (e.g., Cyrillic `а` instead of Latin `a`). | `exаmple.com` (renders identically in browsers, resolves via Punycode `xn--exmple-cva.com`) | Modern browser Punycode display alerts, DNS threat feeds. |
| **Subdomain Spoofing** | Places the trusted brand name as a subdomain of an attacker-controlled root domain. | `login.example.com.attacker-site.xyz` | Read URLs right-to-left before the first single `/` (identify true root domain). |

> [!WARNING]
> **How to Read a URL on the Security+ Exam:**
> Always inspect the **registered domain immediately to the left of the first single forward slash (`/`)**.
> In `https://secure.microsoft.com.verify-account.ru/login`:
> - `secure.microsoft.com` is merely a **subdomain** controlled by the attacker!
> - The actual destination domain is **`verify-account.ru`**.

---

## 🏢 Physical Impersonation & Tailgating / Piggybacking

Impersonation also breaks physical perimeter controls:
- **Tailgating:** Following an authorized person through a secure door **without their knowledge or consent** (e.g., catching the door right before it latches).
- **Piggybacking:** Following an authorized person through a secure door **with their consent**—typically achieved through impersonation/pretexting (e.g., wearing a delivery uniform while carrying heavy boxes so a polite employee holds the door open).
- **Primary Defenses:** Access Control Vestibules (mantraps), turnstiles, mandatory visible ID badge policies, and a culture where challenging unbadged strangers is rewarded, never punished.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What is Pretexting?* Inventing a **fabricated scenario or backstory** to manipulate a victim into disclosing sensitive data or bypassing controls.
2. *What is Typosquatting?* Registering common **misspellings of legitimate domains** (e.g., `goggle.com`) to capture mistyped traffic for credential harvesting or malware delivery.
3. *What is a Homograph Attack?* Substituting **lookalike Unicode/non-Latin characters** in a domain name so it appears identical to a legitimate brand.
4. *How does Piggybacking differ from Tailgating?* **Piggybacking** involves the authorized employee's **consent** (often tricked via impersonation); **Tailgating** occurs **without consent**.
5. *Which part of `https://portal.bank.com.auth-check.net/sign-in` is the actual domain?* **`auth-check.net`**.
