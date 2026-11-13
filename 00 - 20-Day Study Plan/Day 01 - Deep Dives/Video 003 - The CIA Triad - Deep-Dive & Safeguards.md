# Video 003: The CIA Triad – Deep-Dive & Safeguards

**Video Link:** [▶️ Watch Video #003 on YouTube](https://www.youtube.com/watch?v=SBcDGb9l6yo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=3)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 01 - Security Controls, CIA Triad & Zero Trust|Day 01: Security Controls, CIA Triad & Zero Trust]]  
**CompTIA Objective:** **1.2 Explain the importance of using appropriate cryptographic solutions and security concepts (CIA Triad).**

---

## 🏛️ The Cornerstone of Information Security: The CIA Triad
The **CIA Triad** (Confidentiality, Integrity, and Availability) forms the foundational benchmark of modern cybersecurity. Every security policy, technology implementation, and architecture decision is designed to protect or balance one or more of these three pillars.

```
                              [ Confidentiality ]
                           (Unauthorized Disclosure)
                                   /       \
                                  /         \
                                 /           \
                                /             \
                      [ Integrity ] ------- [ Availability ]
                 (Unauthorized Alteration)   (Denial of Service)
```

---

## 🔒 1. Confidentiality: Protecting Against Unauthorized Disclosure

### Core Concept:
Confidentiality ensures that sensitive information, credentials, and digital assets are accessible **strictly to authorized individuals, entities, or processes**. An adversary or unauthorized insider must not be able to read, capture, or intercept the cleartext data.

### Key Safeguards & Implementation Techniques:
1. **Cryptographic Encryption:**
   - **Data at Rest:** Encrypting stored data on physical media (e.g., full-disk encryption with BitLocker, LUKS, FileVault; database Transparent Data Encryption [TDE]; AES-256).
   - **Data in Transit:** Encrypting data traversing networks (e.g., TLS 1.3 for web/API traffic, IPsec for site-to-site VPNs, SSH for administration).
   - **Data in Use / Processing:** Protecting data residing in active system RAM or CPU registers using Secure Enclaves (e.g., Intel SGX, AMD SEV) and confidential computing.
2. **Access Control & Authorization:**
   - **Least Privilege Principle:** Users receive only the absolute minimum permissions required to perform their daily duties.
   - **Need-to-Know:** Even if a user has top-level security clearance, they are only granted access to data directly relevant to their immediate assignment.
   - **Access Control Lists (ACLs):** Filesystem permissions (NTFS / POSIX) restricting read permissions to specific security groups.
3. **Steganography:**
   - The practice of concealing a secret message or payload inside an ordinary, non-suspicious carrier file (such as hiding text within the least significant bits of a `.jpg` or `.mp3` file).
   - *Difference from Encryption:* Encryption scrambles data so it cannot be read (raising suspicion that secrets exist); steganography hides the very fact that communication is occurring.
4. **Data Masking, Obfuscation & Tokenization:**
   - **Masking:** Replacing sensitive characters with asterisks (e.g., credit card `****-****-****-9821`).
   - **Tokenization:** Replacing a sensitive primary account number (PAN) with a random, non-mathematical surrogate token stored in an encrypted token vault (commonly used in PCI DSS compliance).
5. **Physical Safeguards for Confidentiality:**
   - Privacy screens on laptops to prevent **shoulder surfing** in public or open-office environments.
   - Clean desk / clear screen policies ensuring printouts and sensitive terminals are locked when unattended.

---

## 🛡️ 2. Integrity: Protecting Against Unauthorized Alteration

### Core Concept:
Integrity guarantees that data, code, and system configurations have **not been modified, tampered with, corrupted, or forged** by unauthorized parties, hardware faults, or transmission errors.

> [!NOTE]
> **Crucial Exam Distinction:** Integrity does **NOT** mean data is hidden or encrypted. A plain text file can have 100% integrity if you can mathematically prove that not a single character was changed.

### Key Safeguards & Implementation Techniques:
1. **Cryptographic Hashing:**
   - A mathematical one-way function that converts variable-length input data into a unique, fixed-length string (the "digest" or "hash").
   - **One-Way Property (Preimage Resistance):** It is computationally impossible to reverse a hash back into the original input plaintext.
   - **Avalanche Effect:** Changing even a single bit in a 10 GB file will result in an entirely different, unrecognizable hash output.
   - **Standard Algorithms:** **SHA-256 / SHA-3** (Standard, secure). Algorithms like **MD5** (128-bit) and **SHA-1** (160-bit) are cryptographically broken due to **collision vulnerabilities** (where two different inputs produce the exact same hash output).
2. **Digital Signatures:**
   - Combines cryptographic hashing with asymmetric encryption.
   - The sender hashes the message, then encrypts that hash using their **Private Key**.
   - Proves three things simultaneously: **Integrity** (hash matches), **Authentication** (proves sender's identity), and **Non-Repudiation** (sender cannot deny origination).
3. **Message Authentication Codes (MAC / HMAC):**
   - **HMAC (Hash-based Message Authentication Code):** Combines a cryptographic hash function with a shared secret key. Both parties verify that the message content was not altered and was sent by a party possessing the shared key.
4. **File Integrity Monitoring (FIM):**
   - Software tools (e.g., Tripwire, OSSEC) that continuously monitor critical operating system binaries (`system32`, `/bin/`, `/etc/passwd`) against a known-good cryptographic hash baseline. If a rootkit or attacker edits a system file, an alert triggers immediately.
5. **Version Control & Checksums:**
   - Cyclic Redundancy Checks (CRC) and Git commit hashes tracking unauthorized commits or transmission bit-flips.

---

## ⚡ 3. Availability: Protecting Against System Outages & Downtime

### Core Concept:
Availability ensures that networks, servers, databases, and critical business applications are **reliably accessible and operational for authorized users whenever needed**. Attacks on availability include Distributed Denial of Service (DDoS), ransomware, hardware failures, natural disasters, and power loss.

### Key Safeguards & Implementation Techniques:
1. **Redundancy & Eliminating Single Points of Failure (SPOF):**
   - **Hardware Redundancy:** Dual power supplies, redundant network interface cards (NIC Teaming / Link Aggregation), redundant core switches.
   - **RAID (Redundant Array of Independent Disks):**
     - *RAID 0:* Striping only (**NO FAULT TOLERANCE**; loss of 1 drive loses all data).
     - *RAID 1:* Disk Mirroring (tolerates 1 drive failure).
     - *RAID 5:* Block-level striping with distributed parity (requires min. 3 drives, tolerates 1 drive failure).
     - *RAID 6:* Striping with dual parity (requires min. 4 drives, tolerates 2 drive failures simultaneously).
     - *RAID 10 (1+0):* Striped mirrors (combines speed and redundancy; tolerates multiple drive failures).
2. **Server Clustering & High Availability (HA):**
   - **Active-Active Clustering:** Multiple servers handle incoming client requests concurrently. If one server crashes, the remaining nodes absorb the workload without interruption.
   - **Active-Passive Clustering:** A secondary server sits on standby, continuously synchronizing state with the primary server. Upon primary failure, a heartbeat mechanism triggers automatic failover.
3. **Load Balancing:**
   - Network appliances that distribute traffic across server pools using algorithms (Round Robin, Least Connections, IP Hash) to prevent server overload and automatically redirect traffic around unhealthy nodes.
4. **Power Resilience:**
   - **Uninterruptible Power Supply (UPS):** Battery backups providing immediate, clean power for short intervals (10–30 minutes) to ride out voltage sags or allow graceful server shutdowns.
   - **Emergency Generators:** Diesel or natural gas generators designed to maintain long-term facility power during municipal grid blackouts.
5. **Backups & The 3-2-1 Rule:**
   - **3** Total copies of important business data.
   - **2** Different storage media types (e.g., SAN storage and cloud object storage).
   - **1** Copy stored completely off-site or in an immutable, air-gapped environment (protecting against facility fires and ransomware encryption).
6. **Disaster Recovery (DR) Sites:**
   - **Hot Site:** Fully duplicate, near-instantaneous real-time replica ready to take over operations in minutes (Highest cost).
   - **Warm Site:** Pre-configured hardware and network connections in place, but requires recent backup data restoration before going live (hours to days).
   - **Cold Site:** Empty shell building with electrical wiring and plumbing; requires installing hardware, software, and data from scratch (weeks).

---

## ⚖️ The Security Triad Trade-off: The Exam Reality

Security is an exercise in balance:
- Maximizing **Confidentiality** (e.g., 20-character passwords, triple encryption, strict firewall rules) often reduces **Availability** and usability.
- Maximizing **Availability** (e.g., no firewalls, open Wi-Fi, universal administrative privileges) obliterates **Confidentiality** and **Integrity**.
- Security engineers must implement safeguards that satisfy business requirements while mitigating the specific threat profiles of each asset.

---

## 📌 Self-Check Review Questions
1. An administrator runs a cryptographic hash on a downloaded ISO image and compares it to the vendor's published string. Which pillar of the CIA Triad is being validated?
2. Why does symmetric encryption fail to provide non-repudiation even though it protects confidentiality?
3. Which RAID configuration requires at least four drives and can withstand two simultaneous drive failures without data loss?
4. What is the fundamental difference between data masking and tokenization?

