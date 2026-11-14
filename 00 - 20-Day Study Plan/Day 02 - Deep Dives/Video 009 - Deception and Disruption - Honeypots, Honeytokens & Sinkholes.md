# Video 009: Deception and Disruption – Honeypots, Honeytokens & Sinkholes

**Video Link:** [▶️ Watch Video #009 on YouTube](https://www.youtube.com/watch?v=X_qfMVty4ts&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=9)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 02 - Physical Security, Deception & Change Management|Day 02: Physical Security, Deception & Change Management]]  
**CompTIA Objective:** **1.2 Compare and contrast fundamental security concepts.**

---

## 🎯 What are Deception and Disruption Technologies?

In traditional cybersecurity, defenders build perimeter walls and monitor logs. In **Deception and Disruption**, defenders deliberately introduce **controlled traps, decoys, and false pathways** into the environment. 

The two primary goals are:
1. **Deception:** Mislead adversaries into attacking bogus targets so security teams can observe their Tactics, Techniques, and Procedures (TTPs) without risking real assets.
2. **Disruption:** Break the attacker's automation, slow down their reconnaissance, and actively sever or redirect malicious traffic (e.g., botnet Command and Control).

```
Attacker Probes Network
         │
         ├───► Production Server ────────► Real Assets Protected
         │
         ├───► Honeypot Server  ────────► Decoy OS logs attacker keystrokes & tools
         │
         ├───► Honeyfile ("passwords.xlsx") ─► Webhook triggers immediate high-priority alert
         │
         └───► Malware calls C2 domain ──► DNS Sinkhole intercepts and redirects to 127.0.0.1
```

---

## 🪤 Deception Technologies Breakdown

### 1. Honeypots
- **Definition:** An isolated, sacrificial server or appliance designed specifically to appear vulnerable, attractive, and accessible to unauthorized attackers.
- **Key Characteristics:**
  - Has **zero legitimate business traffic**.
  - Any connection or interaction with a honeypot is inherently suspicious and represents an immediate, high-fidelity security alert.
  - Generates virtually **zero false positives**.
- **Interaction Levels:**
  - **Low-Interaction Honeypot:** Simulates only basic network services (e.g., listening on port 21 FTP or port 22 SSH) to grab attacker IPs and connection attempts without exposing a full operating system. Low risk, easy to manage.
  - **High-Interaction Honeypot:** Runs a real, full operating system and applications. Allows attackers to upload malware, execute root commands, and pivot, giving defenders deep forensic insight into zero-day exploits. Requires strict isolation to prevent attackers from using it to compromise real production networks.

### 2. Honeynets
- **Definition:** An entire network segment populated with multiple interconnected honeypots, decoy databases, web servers, and fake Active Directory domains.
- **Purpose:** Mimics a realistic corporate enterprise network to observe lateral movement, privilege escalation, and reconnaissance behaviors across subnets.

### 3. Honeytokens
- **Definition:** Decoy pieces of digital information (such as fake user credentials, dummy AWS API keys, fake credit card numbers, or bogus database records) that have no legitimate operational use.
- **How It Works:**
  - A fake user account `admin_backup` is created in Active Directory with no assigned mailbox or responsibilities.
  - A fake AWS access key is deliberately committed into an internal repository.
  - If that key or account is ever used to authenticate, an automated SIEM alert fires instantly because no legitimate user has any reason to access it.

### 4. Honeyfiles (Canary Tokens)
- **Definition:** Attractive decoy files planted on file servers, desktops, or cloud shares (e.g., `Executive_Salaries_2026.xlsx`, `Database_Passwords.txt`).
- **Mechanism:** When opened, the document executes an embedded script or queries an external beacon server (canary URL), notifying security teams of the user, machine IP, and exact timestamp of the file access.

---

## 🛑 Disruption Technologies Breakdown

### 1. DNS Sinkholing
- **Definition:** A defensive technique where a DNS server is configured to return a false or controlled IP address (such as `127.0.0.1` or a forensic analysis host) when resolving known malicious domain names.
- **Primary Use Cases:**
  - **Command and Control (C2) Neutralization:** When malware infects an internal host and attempts to resolve `evil-botnet-c2.com`, the sinkhole DNS resolves it to an internal listening server rather than the attacker's server.
  - **Infection Identification:** Security analysts can look at incoming traffic to the sinkhole IP to pinpoint exactly which internal devices are infected with malware.

```
Infected Internal Host
       │
       ▼ [1. Resolves malicious-c2.com]
Corporate Internal DNS Server
       │
       ▼ [2. Detects domain on Threat Feed Blocklist]
Returns Sinkhole IP: 10.10.10.254 (Controlled Forensic Listener)
       │
       ▼ [3. Malware attempts C2 communication]
Sinkhole Appliance: Logs infected host IP, MAC address, and payload for remediation!
```

### 2. Fake Services, Decoy Routes & Tarpits
- **Tarpit (e.g., LaBrea):** Intentionally slows down network scanning by accepting TCP connections but completing data transfers one byte at a time with artificial delays, consuming attacker resources and frustrating automated scanners.
- **Decoy Routes / Bogus Responses:** Network routers provide false routing tables or randomized responses to port scans, rendering attacker network maps useless.

---

## 📊 Summary Comparison: Honeypot vs. Honeynet vs. Honeytoken vs. DNS Sinkhole

| Concept | Nature | What is Decoyed / Controlled? | Primary Goal |
| :--- | :--- | :--- | :--- |
| **Honeypot** | System / Server | A single decoy server running simulated or real services. | Attract attackers, capture payloads, generate high-fidelity alerts. |
| **Honeynet** | Network Subnet | An entire network of simulated servers and switches. | Observe lateral movement and complex network attack stages. |
| **Honeytoken** | Data / Credential | Bogus API keys, fake database entries, dummy admin logins. | Detect data exfiltration and credential theft with zero false positives. |
| **Honeyfile** | File / Document | Decoy spreadsheet or text file with embedded beacon. | Detect unauthorized file share browsing or ransomware staging. |
| **DNS Sinkhole** | Network Protocol / DNS | IP resolution for known malicious domain names. | Sever malware C2 channels and identify infected internal endpoints. |

---

## ⚠️ Exam Traps & Real-World Nuances

1. **Honeypot vs. Honeytoken:** If the question describes an intentionally fake **server or computer**, it is a **Honeypot**. If it describes fake **data, an API key, or a dummy database entry**, it is a **Honeytoken**.
2. **False Positive Rate:** Deception technologies have an exceptionally **low false positive rate** because legitimate employees and business systems have zero justification for contacting decoy systems or utilizing honeytokens.
3. **DNS Sinkholing vs. Web Proxy Filtering:** A web proxy blocks HTTP/HTTPS requests at the application layer. A **DNS Sinkhole** acts earlier in the chain at the **name resolution (DNS) level**, preventing any transport-layer connection to malicious domains regardless of application port.

