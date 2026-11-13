# Video 005: AAA Framework – Identification & Authentication Factors

**Video Link:** [▶️ Watch Video #005 on YouTube](https://www.youtube.com/watch?v=AhaZtj5P2a8&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=5)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 01 - Security Controls, CIA Triad & Zero Trust|Day 01: Security Controls, CIA Triad & Zero Trust]]  
**CompTIA Objective:** **1.2 Explain fundamental security concepts (Authentication, Authorization, Accounting - AAA).**

---

## 🏛️ The Identity Access Lifecycle: The I-AAA Model
While historically referred to as **AAA** (Authentication, Authorization, and Accounting), modern enterprise security models and CompTIA SY0-701 explicitly incorporate **Identification** as the mandatory precursor.

```
┌──────────────────┐      ┌──────────────────┐      ┌──────────────────┐      ┌──────────────────┐
│  IDENTIFICATION  │ ──>  │  AUTHENTICATION  │ ──>  │  AUTHORIZATION   │ ──>  │    ACCOUNTING    │
│  "Who are you?"  │      │ "Prove it to me" │      │ "What can you do"│      │ "Track actions"  │
│ (Username, Badge)│      │ (Password, TOTP) │      │ (Read/Write, RBAC│      │ (Logs, Audits)   │
└──────────────────┘      └──────────────────┘      └──────────────────┘      └──────────────────┘
```

---

## 🪪 1. Identification
- **Definition:** The initial assertion or claim of an identity made by a subject (a human user, a service account, or a connected device) to a system.
- **Characteristics:** Identification is public, not secret. Simply asserting an identity does not grant any access.
- **Real-World Examples:**
  - Typing a username (`alice.smith`) into a login screen.
  - Presenting an employee badge or smartcard serial number.
  - An email address entered into an authentication portal.
  - A device MAC address or IP address announcing itself on a network.

---

## 🔑 2. Authentication & The 5 Authentication Factors

- **Definition:** The technical process of proving that the subject is genuinely who they claim to be by verifying credentials.

### The 5 Recognized Authentication Factors:

| Factor Type | Description & Characteristics | Real-World Exam Examples |
| :--- | :--- | :--- |
| **1. Something You Know** | Secrets stored solely in human memory. Most common, but vulnerable to phishing, brute-force, and credential stuffing. | • Passwords & Complex Passphrases<br>• Personal Identification Numbers (PINs)<br>• Challenge/Security Questions (e.g., "Mother's maiden name") |
| **2. Something You Have** | A physical or digital possession in the user's custody. Resistant to remote password guessing. | • Hardware Security Keys (YubiKey, FIDO2/WebAuthn)<br>• Smart Cards & Common Access Cards (CAC/PIV)<br>• Software Authenticator Apps (Google/Microsoft Authenticator generating 30-sec TOTP codes)<br>• USB cryptographic dongles |
| **3. Something You Are** | Inherent biological and physiological characteristics of the human body (**Biometrics**). | • Fingerprint scanners<br>• Facial recognition cameras (TrueDepth / IR)<br>• Iris scans (pattern of colored ring of eye)<br>• Retina scans (blood vessel patterns at back of eye - highly accurate, invasive) |
| **4. Somewhere You Are** | Geographic location or physical network proximity of the authentication attempt. | • GPS coordinates of mobile devices<br>• Geofencing (restricting app access inside corporate perimeter)<br>• IP address whitelisting & Geo-IP country blocking |
| **5. Something You Do** | Behavioral characteristics and dynamic human patterns analyzed over time. | • Keystroke dynamics (typing speed, pause duration between keys)<br>• Signature dynamics (pressure, stroke speed on a stylus pad)<br>• Gait analysis (walking cadence captured by mobile sensors) |

### Multi-Factor Authentication (MFA) vs Multi-Step Authentication:
> [!IMPORTANT]
> **The Golden Exam Rule for MFA:** True Multi-Factor Authentication requires **TWO OR MORE DIFFERENT FACTORS**.
> - Password [Know] + SMS Code [Have] = **MFA** (2 different factors).
> - Password [Know] + Fingerprint [Are] = **MFA** (2 different factors).
> - Password [Know] + PIN [Know] = **NOT MFA**. This is merely multi-step single factor authentication!

---

## 🛡️ 3. Authorization

- **Definition:** The process of determining and enforcing what permissions, data sets, network segments, and administrative rights an authenticated identity is permitted to access.
- **Guiding Principles:**
  - **Principle of Least Privilege:** Users and service accounts are granted only the minimum access rights essential to execute their defined duties.
  - **Need-to-Know:** Access to specific confidential datasets is limited strictly to those requiring it for active work, regardless of job title or clearance level.
  - **Separation of Duties:** Splitting critical tasks between multiple people to prevent fraud or unauthorized actions (e.g., one person requests a purchase, a second person approves it).

### Access Control Models Evaluated in SY0-701:
- **Role-Based Access Control (RBAC):** Permissions are assigned to organizational roles (e.g., "Tier 1 Helpdesk", "Billing Specialist"). Users are placed into roles based on their job descriptions.
- **Discretionary Access Control (DAC):** The data owner controls who has access. The creator of a folder determines which users have read or write rights (e.g., standard Windows/Linux NTFS/POSIX permissions).
- **Mandatory Access Control (MAC):** Strict hierarchical clearance levels (Top Secret, Secret, Confidential) and object labels enforced centrally by the OS kernel. Users cannot override or change permissions (e.g., SELinux, military environments).
- **Attribute-Based Access Control (ABAC):** Next-generation dynamic model evaluating multi-variable policies using attributes: Subject (user role, department), Object (data classification), Action (read, delete), and Environment (time of day, network location, device security posture).

---

## 📊 4. Accounting (and Auditing)

- **Definition:** The continuous recording, tracking, and reviewing of user and system activities, session durations, resource consumption, and data alterations.
- **Core Functions:**
  1. **Forensics & Incident Response:** Following a breach, audit logs provide the exact timeline: which account logged in, what IP address was used, which database tables were exfiltrated, and what privileges were escalated.
  2. **Non-Repudiation:** Unalterable logs eliminate plausible deniability.
  3. **Compliance & Regulatory Reporting:** Demonstrating compliance with standards (PCI DSS Requirement 10, HIPAA, SOX, GDPR) which legally require storing and protecting access logs.
  4. **Resource Management:** Billing cloud compute instances or measuring bandwidth consumption across subnets.

### Standard Accounting Protocols:
- **RADIUS (Remote Authentication Dial-In User Service):** Centralized AAA system. Combines authentication and authorization over UDP 1812, while dedicated accounting runs over UDP 1813. Encrypts only the password.
- **TACACS+ (Terminal Access Controller Access-Control System Plus):** Cisco-designed enterprise AAA protocol. Separates authentication, authorization, and accounting into distinct modules over TCP port 49. **Encrypts the entire packet payload**.

---

## 📌 Self-Check Review Questions
1. If a system requires a 12-character alphanumeric password and a 6-digit numeric PIN, is this an example of Multi-Factor Authentication (MFA)? Why or why not?
2. Which authentication factor does keystroke dynamics or signature analysis fall under?
3. What is the fundamental difference between Authentication and Authorization?
4. In enterprise network administration, which protocol encrypts the entire payload and separates authentication from authorization: RADIUS or TACACS+?

