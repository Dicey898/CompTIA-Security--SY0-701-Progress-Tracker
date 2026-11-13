# Video 002: Security Controls – Categories & Functional Types

**Video Link:** [▶️ Watch Video #002 on YouTube](https://www.youtube.com/watch?v=STM3EUvL7wg&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=2)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 01 - Security Controls, CIA Triad & Zero Trust|Day 01: Security Controls, CIA Triad & Zero Trust]]  
**CompTIA Objective:** **1.1 Compare and contrast various types of security controls.**

---

## 🎯 What is a Security Control?
A **security control** (safeguard or countermeasure) is any mechanism, process, device, policy, or physical barrier designed to **prevent, detect, counteract, or minimize** security risks to physical property, computer systems, networks, or informational assets.

CompTIA SY0-701 evaluates controls along **two distinct axes**:
1. **Control Category** (*HOW* the control is implemented)
2. **Control Function / Type** (*WHAT GOAL* the control achieves)

---

## 🏗️ Axis 1: Control Categories (Implementation Methods)

The category answers: *“Through what mechanism does this control operate?”*

| Category | Description | Primary Mechanisms | Real-World Exam Examples |
| :--- | :--- | :--- | :--- |
| **Technical (Logical)** | Implemented through computer hardware, software algorithms, network appliances, or firmware configurations. | Automated logic, code, network protocols, digital access restrictions. | • Next-Gen Firewalls (NGFW)<br>• Access Control Lists (ACLs)<br>• Intrusion Prevention Systems (IPS)<br>• Disk/File Encryption (BitLocker, AES-256)<br>• Endpoint Detection & Response (EDR)<br>• Multi-Factor Authentication (MFA) algorithms |
| **Managerial (Administrative)** | Strategic oversight, governance guidelines, administrative policies, and management directives. | Executive leadership, regulatory compliance, risk documentation. | • Enterprise Security Policies & Standards<br>• Formal Risk Assessments<br>• Vendor Due Diligence & Third-Party Audits<br>• Business Continuity Plans (BCP)<br>• Change Management Policies |
| **Operational** | Executed and maintained by human personnel as part of everyday organizational routines and workflows. | Human actions, standard operating procedures (SOPs), manual checks. | • Security Awareness Training seminars<br>• Background checks on new hires<br>• Physical visitor escorting and manual sign-in logs<br>• Incident response team tabletop exercises<br>• Clean desk and clear screen manual audits |
| **Physical** | Tangible, real-world objects and structural barriers that prevent direct physical access to buildings, server rooms, or hardware. | Concrete, steel, locks, security personnel, environmental barriers. | • Perimeter fences, barbed wire, and anti-ram bollards<br>• Access control vestibules (mantraps)<br>• Biometric thumbprint door scanners<br>• Video surveillance cameras (CCTV)<br>• Server rack lock keys and cable locks |

---

## 🎯 Axis 2: Control Functions (Control Purpose & Timing)

The functional type answers: *“What is the operational goal and when does this control act relative to an incident?”*

```
                              ┌────────────────────────────────────────┐
                              │            Control Functions           │
                              └──────────────────┬─────────────────────┘
                 ┌───────────────────────────────┼───────────────────────────────┐
                 ▼                               ▼                               ▼
          [ Preventive ]                  [ Detective ]                   [ Corrective ]
       Stops incident before           Identifies incident in          Reverses damage after
         it can take place            progress or after the fact         incident has occurred
       (Firewalls, Door Locks)           (Audit Logs, NIDS)             (Backups, OS Re-imaging)
                 │                               │                               │
                 ▼                               ▼                               ▼
          [ Deterrent ]                   [ Compensating ]                [ Directive ]
       Discourages attacker            Alternative safeguard           Mandates compliance
        by signaling risks              when primary is blocked         through formal rules
       (Warning Signs, Cameras)        (Air-gap legacy machine)       (AUP, Mandatory Vacation)
```

### 1. Preventive Controls
- **Goal:** Proactively block a security incident or unauthorized action from occurring.
- **Key Exam Examples:**
  - Firewalls blocking unauthorized ports (e.g., Telnet port 23).
  - IPS (Intrusion Prevention System) actively resetting malicious TCP connections.
  - Mandatory badge access reader on server room doors.
  - Least privilege file system permissions (preventing users from modifying system files).

### 2. Deterrent Controls
- **Goal:** Psychologically discourage an attacker or insider from attempting an unauthorized act by warning of consequences or displaying visible monitoring.
- *Nuance:* A deterrent does not physically stop an attacker, but convinces them the risk of getting caught outweighs the reward.
- **Key Exam Examples:**
  - "Warning: Area Under 24/7 Video Surveillance" signs.
  - Highly visible security guard patrolling the lobby.
  - Splash-screen legal warning banners displayed upon corporate network login.
  - Dummy / decoy security cameras.

### 3. Detective Controls
- **Goal:** Discover, identify, and alert administrators to an ongoing attack, unauthorized modification, or security policy breach.
- **Key Exam Examples:**
  - Network Intrusion Detection Systems (NIDS) alerting on known attack signatures.
  - Security Information and Event Management (SIEM) systems correlating log anomalies.
  - File Integrity Monitoring (FIM, e.g., Tripwire) checking hash changes on critical binaries.
  - Security camera (CCTV) recordings reviewed during a post-incident forensic investigation.
  - Physical motion sensors triggered after hours in a restricted facility.

### 4. Corrective Controls
- **Goal:** Mitigate consequences, remediate damage, and restore systems back to their known-good, pre-incident operational state.
- **Key Exam Examples:**
  - Restoring files from off-site or immutable backups after a ransomware attack.
  - Automated antivirus quarantine or process termination of an active Trojan.
  - Re-imaging a compromised laptop with a standardized corporate golden image.
  - Applying an emergency vendor security patch to close an exploited zero-day vulnerability.

### 5. Compensating Controls
- **Goal:** Provide an alternative, temporary, or supplementary safeguard when a primary security control cannot be implemented due to technical limitations, legacy systems, or excessive cost.
- **Key Exam Examples:**
  - *Scenario:* A manufacturing facility relies on specialized industrial equipment running unsupported Windows XP that cannot be patched.
  - *Compensating Solution:* Place the legacy machine on an isolated, non-routable VLAN, restrict all internet access, and require a jump host with MFA for administrative connections.
  - *Scenario:* A small branch office cannot afford a full-time armed security guard.
  - *Compensating Solution:* Deploy high-resolution CCTV cameras, door contact sensors, and a monitored third-party alarm service.

### 6. Directive Controls
- **Goal:** Formally prescribe, mandate, or dictate required behavior, operational processes, or compliance actions through explicit organizational policy or regulatory orders.
- **Key Exam Examples:**
  - **Acceptable Use Policy (AUP):** Mandating that employees cannot connect personal USB drives to company workstations.
  - **Mandatory Vacation Policy:** Requiring finance staff to take two consecutive weeks off so another employee reviews their books (uncovering fraud).
  - Compliance guidelines requiring annual mandatory security awareness training.

---

## 🧩 The Professor Messer Control Matrix (Exam Scenarios)

CompTIA examination questions frequently ask you to identify a control that fits **both** an implementation category and a functional goal:

| Control Mechanism | Implementation Category | Functional Goal | Explanation |
| :--- | :--- | :--- | :--- |
| **Next-Gen Firewall Rule** | Technical | Preventive | Configured in software/hardware to block malicious IP traffic before it enters. |
| **"Authorized Personnel Only" Sign** | Physical / Managerial | Deterrent | A physical sign that discourages intruders by announcing restrictions. |
| **Reviewing SIEM Audit Logs** | Operational / Technical | Detective | Human or automated review identifying anomalies and intrusion indicators. |
| **Restoring Snapshot from SAN Backup** | Technical / Operational | Corrective | Reversing data corruption or ransomware infection to restore business continuity. |
| **Isolating Legacy SCADA on an Air-Gapped VLAN** | Technical | Compensating | Alternative barrier used because the legacy system cannot support modern encryption or patching. |
| **Employee Acceptable Use Agreement (AUP)** | Managerial | Directive | Formal written policy directing acceptable and prohibited user actions. |
| **Security Guard at Entrance Checking Badges** | Operational / Physical | Preventive & Deterrent | Human security verifying credentials (preventive) and visibly signaling defense (deterrent). |

---

## 📌 Self-Check Review Questions
1. An organization operates a legacy medical imaging machine that cannot receive modern OS patches. The security team isolates it on a separate subnet and monitors all inbound packets. What functional control type is this?
2. How does a *Preventive* control differ from a *Deterrent* control in terms of actual physical or logical capability?
3. What is the difference between an *Operational* control and a *Managerial* control?
4. Identify both the Category and Function of an Automated File Integrity Monitoring (FIM) tool that checks hashes of `/etc/passwd`.

