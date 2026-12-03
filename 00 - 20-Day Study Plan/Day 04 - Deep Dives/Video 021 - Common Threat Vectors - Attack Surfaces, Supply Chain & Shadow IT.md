# Video 021: Common Threat Vectors – Attack Surfaces, Supply Chain & Shadow IT

**Video Link:** [▶️ Watch Video #021 on YouTube](https://www.youtube.com/watch?v=4lAbGpTDZ18&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=21)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 04 - Threat Actors, Vectors & Social Engineering|Day 04: Threat Actors, Vectors & Social Engineering]]  
**CompTIA Objective:** **2.2 Explain common threat vectors and attack surfaces.**

---

## 🧭 Threat Vector vs. Attack Surface

Before analyzing individual pathways, lock in the distinction between these two frequently confused exam terms:

```
┌──────────────────────────────────────────────────────────────────────────────┐
│  ATTACK SURFACE = Total sum of all exposed entry points & interfaces         │
│  (Open ports, web forms, cloud buckets, USB ports, Wi-Fi, employees)         │
│                                                                              │
│  THREAT VECTOR  = The specific path or method an attacker uses to strike     │
│  (Phishing email, compromised vendor update, rogue USB drive, unpatched API) │
└──────────────────────────────────────────────────────────────────────────────┘
```

- **Analogy:** A house's **attack surface** is every unlocked door, window, chimney, and garage keypad. A burglar crawling through the back kitchen window is the **threat vector**.
- **Goal of Security Teams:** Continuously perform **Attack Surface Reduction (ASR)** by closing unnecessary ports, disabling unused services, enforcing least privilege, and removing default configurations.

---

## 📨 Message-Based Threat Vectors

Message-based vectors remain the **#1 initial access pathway** in real-world enterprise breaches:

1. **Email:**
   - Delivers malicious attachments (macro-enabled `.docm`/`.xlsm`, password-protected ZIPs, HTML smuggling) and credential-harvesting links.
   - Mitigated via **SPF, DKIM, DMARC**, Secure Email Gateways (SEG), attachment sandboxing, and phishing-resistant MFA (FIDO2).
2. **Short Message Service (SMS):**
   - Delivers **Smishing** links to mobile devices, where small screens obscure full URLs and corporate email filters have zero visibility.
3. **Instant Messaging (IM) & Collaboration Platforms:**
   - Slack, Microsoft Teams, WhatsApp, and Discord allow attackers (or compromised guest accounts) to send malicious files or social engineering lures inside trusted chat channels.

---

## 🖼️ Image-Based, File-Based & Voice Vectors

- **Image-Based Vectors:** Attackers embed malicious payloads, stealer code, or covert C2 instructions inside image files (`.jpg`, `.png`, `.svg`) using steganography or malformed image parser exploits—or use **QR codes (Quishing)** inside image emails to bypass text-based URL scanners.
- **File-Based Vectors:** Malicious PDFs, Office macros, ISO/IMG container files (which bypass Mark-of-the-Web warnings), and trojanized software installers.
- **Voice Calls (Vishing):** Phone and VoIP calls exploiting real-time vocal urgency, Caller ID spoofing, and AI voice cloning to bypass text filters entirely.

---

## 💾 Removable Devices & Physical Vectors

- **Removable Media (USB Flash Drives, External HDDs, SD Cards):**
  - Can bridge **air-gapped networks** (e.g., Stuxnet).
  - **BadUSB / Rubber Ducky:** USB devices with reprogrammed firmware that impersonate a **Human Interface Device (HID) keyboard**, injecting pre-programmed PowerShell commands in milliseconds the instant they are plugged in.
  - **Mitigation:** Disable USB mass storage via Group Policy/MDM, enforce physical port locks, and block unauthorized HID devices.

---

## 🌐 Vulnerable Software, Unsupported Systems & Unsecure Networks

| Vector Category | Core Exposure | Real-World Exam Example | Primary Mitigation |
| :--- | :--- | :--- | :--- |
| **Vulnerable Software** | Client-side (browsers, PDF readers) or agentless/server-side flaws lacking patches. | Unpatched public-facing VPN appliance or web server CVE. | Timely patch management, WAF, virtual patching. |
| **Unsupported Systems (EOL / EOSL)** | Hardware/OS past End-of-Life no longer receiving vendor security patches. | Legacy Windows Server 2012 or industrial SCADA PLC. | Upgrade/replace; if impossible, apply **compensating controls** (VLAN isolation / air gap). |
| **Unsecure Wireless Networks** | Open public Wi-Fi, deprecated WEP/WPA2-TKIP, or unencrypted Bluetooth. | Attacker eavesdropping on corporate laptop at a coffee shop. | Enforce always-on VPN, WPA3-Enterprise (802.1X), disable auto-connect. |
| **Unsecure Wired / Cellular** | Unprotected wall Ethernet jacks in lobbies; IMSI catchers / 2G downgrade attacks. | Visitor plugging a rogue laptop into a conference room wall jack. | **802.1X NAC**, MAC port security, disable unused switch ports. |

---

## 🔗 Supply Chain Vectors (Vendor, MSP & Software Dependencies)

A **Supply Chain Attack** targets a less-secured upstream third party to gain trusted, downstream access to dozens or thousands of target organizations simultaneously.

```
[ Attacker ] ──► Compromises [ Upstream Software Vendor / MSP / Hardware Factory ]
                                               │
                     Pushes Digitally Signed Malicious Update / Implant
                                               │
                 ┌─────────────────────────────┼─────────────────────────────┐
                 ▼                             ▼                             ▼
           [ Victim Org A ]              [ Victim Org B ]              [ Victim Org C ]
       (Trusts signed update!)       (Trusts signed update!)       (Trusts signed update!)
```

### Three CompTIA Supply Chain Categories:
1. **Managed Service Providers (MSPs):** MSPs hold privileged remote monitoring and management (RMM) credentials across hundreds of client networks. Compromising one MSP grants the attacker keys to every client.
2. **Vendors & Software Suppliers:** Injecting backdoors into legitimate software build pipelines (e.g., **SolarWinds Orion** update) or compromising open-source packages (npm, PyPI).
3. **Suppliers (Hardware & Components):** Tampering with physical chips, motherboards, or firmware during manufacturing or transit before delivery to the customer.

---

## ⚙️ Open Service Ports, Default Credentials & Human Vectors

- **Open Service Ports:** Every listening TCP/UDP port (e.g., exposed RDP `3389`, SMB `445`, Telnet `23`) widens the network attack surface. Perform regular `nmap` audits and close all non-essential ports.
- **Default Credentials:** Factory logins (`admin/admin`, `root/toor`, SNMP `public`) on routers, IoT cameras, and switches are targeted immediately by automated botnets (like Mirai).
- **Human Vectors / Social Engineering:** Even with impenetrable firewalls and AES-256 encryption, manipulating an authorized user into clicking a link or granting access circumvents every technical barrier.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What is the difference between a Threat Vector and an Attack Surface?* A **Threat Vector** is the attack pathway/method; an **Attack Surface** is the total sum of all reachable entry points.
2. *Why are MSPs prime Supply Chain targets?* Compromising a single MSP's remote management tools yields privileged access to **all downstream client networks**.
3. *How does a BadUSB / Rubber Ducky bypass USB storage blocks?* It impersonates a **USB keyboard (HID)** to type malicious commands automatically.
4. *How do you secure an End-of-Life (EOL) system that cannot be upgraded?* Deploy **compensating controls** such as strict network segmentation (isolated VLAN) or air-gapping.
5. *Which vector is the #1 initial access mechanism in enterprise breaches?* **Message-based (Email / Phishing)**.
