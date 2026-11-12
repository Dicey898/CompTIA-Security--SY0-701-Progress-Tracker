# Performance-Based Questions (PBQ) Strategy Guide

## Overview of PBQs on Security+ SY0-701
At the beginning of your exam, you will encounter **2 to 5 Performance-Based Questions (PBQs)** before the standard multiple-choice questions. PBQs test practical skills using interactive simulations, drop-down configuration tables, and terminal/log analysis.

> [!TIP] Professor Messer Time Management Tip
> If you encounter an intimidating, multi-part PBQ as Question 1, **flag it, skip it, and proceed through the multiple-choice questions first**. Return to the PBQs in your final 30 minutes. This prevents panicking and ensures you answer all standard questions.

---

## Common PBQ Types & Solving Techniques

### 1. Firewall Access Control List (ACL) Configuration
- You are shown a network diagram with an untrusted client, web server in a DMZ, internal database, and management subnet.
- **Rules to Remember:**
  - Firewalls process rules **top-down**; first matching rule takes effect.
  - Final rule must always be **Implicit Deny (Deny Any Any)**.
  - Inbound web traffic: Permit `Src: Any`, `Dst: Web_Server_IP`, `Port: 443 (HTTPS)`.
  - Web server to database: Permit `Src: Web_Server_IP`, `Dst: DB_IP`, `Port: 1433/3306`.
  - Drop all direct external access to internal subnets.

### 2. Matching Attacks to Network Logs & Headers
- **SQLi in HTTP GET Log:** Look for `' OR 1=1`, `UNION SELECT`, `--`, `%27%20OR`.
- **XSS in URL or Form Log:** Look for `<script>`, `alert()`, `document.cookie`, `<img> onerror=`.
- **Path Traversal Log:** Look for `../../etc/passwd` or `..\\..\\boot.ini`.
- **ARP Poisoning in Arp Table:** Two different IP addresses associated with the **identical MAC address**.
- **Brute Force / Password Spraying in Auth Log:**
  - *Brute Force:* Many failed login events against a *single account* with different passwords.
  - *Password Spraying:* One failed login event across *many different usernames* within seconds.

### 3. Securing a Wireless Access Point
- Choose **WPA3-Enterprise** (or WPA3-Personal if enterprise server unavailable).
- Authentication: 802.1X with central **RADIUS server (Port 1812)**.
- Disable **WPS (Wi-Fi Protected Setup)** immediately (vulnerable to brute force).
- Disable legacy protocols (WEP, WPA, TKIP).
- Adjust power transmission levels to prevent signal bleed outside building boundaries.

### 4. Incident Response Host Isolation
- When malware is detected on a workstation, choose: **Disconnect network cable or disable Wi-Fi adapter (Network Isolation)**.
- **DO NOT reboot or power off the machine**, as this destroys volatile RAM evidence needed for forensic investigation (Order of Volatility!).
