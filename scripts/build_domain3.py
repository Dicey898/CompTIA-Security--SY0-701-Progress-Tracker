import os

def get_domain3_notes():
    notes = {}
    
    notes["03 - Domain 3 - Security Architecture/3.0 - Domain 3 Overview.md"] = """# Domain 3: Security Architecture (18% of Examination)

## Overview
Domain 3 comprises **18% of the CompTIA Security+ SY0-701 exam** (approximately 16 questions).

This domain tests your knowledge of how to build, analyze, and defend modern enterprise architectures. It covers cloud environments, on-premises and hybrid infrastructure, virtualization, microservices, secure network design, data protection methodologies, and enterprise resilience / business continuity planning.

---

## Exam Objectives in Domain 3
- [[3.1 - Architecture Models, Cloud & Virtualization|3.1 Compare and contrast security implications of different architecture models]]
- [[3.2 - Securing Infrastructure & Network Design|3.2 Given a scenario, apply security principles to secure enterprise infrastructure]]
- [[3.3 - Data Protection Strategies & Sanitization|3.3 Compare and contrast concepts and strategies to protect data]]
- [[3.4 - Resilience, High Availability & Disaster Recovery|3.4 Explain the importance of resilience and business continuity in security architecture]]

---

## High-Yield Concepts & Exam Tips
1. **Cloud Shared Responsibility Model:**
   - **SaaS:** Cloud service provider (CSP) manages everything except data classification and user access.
   - **PaaS:** CSP manages infrastructure and OS runtime; customer manages application code and data.
   - **IaaS:** CSP manages physical hardware and hypervisor; customer manages OS, patching, middleware, networking, and data.
2. **Network Security Design:** Know where to place **DMZ**, Web Application Firewalls (WAF), Proxies, and how **Zero Trust Network Access (ZTNA)** supersedes traditional perimeter VPNs.
3. **Data States & Protections:** Know how data is protected in each state:
   - *Data at Rest:* AES-256 Full Disk Encryption (BitLocker), database encryption.
   - *Data in Transit:* TLS 1.3, IPsec, SSH/SFTP.
   - *Data in Use:* Enclaves, secure memory, homomorphic encryption.
4. **Data Sanitization Terms:** Differentiate **Clearing** (logical wipe, overwrite with zeros), **Purging** (degaussing, cryptographic erase; cannot be reconstructed using laboratory techniques), and **Destroying** (physical shredding/melting).
5. **Business Continuity Metrics:** Memorize the exact definitions for **RTO** (maximum allowable downtime), **RPO** (maximum allowable data loss measured in time), **MTBF**, and **MTTR**.

---
## Related Flashcard Decks
- [[Anki Decks/Domain_3_Security_Architecture.tsv|Domain 3 Anki Flashcard TSV]]
- [[Anki Decks/CompTIA_Security_Plus_SY0-701_Master_Deck.tsv|Full SY0-701 Master Deck]]
"""

    notes["03 - Domain 3 - Security Architecture/3.1 - Architecture Models, Cloud & Virtualization.md"] = """# 3.1 Architecture Models, Cloud & Virtualization

## 1. Cloud Service Models & The Shared Responsibility Matrix

```
┌─────────────────┬──────────────────┬──────────────────┬──────────────────┐
│ Component       │ IaaS             │ PaaS             │ SaaS             │
├─────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ Data & Access   │ Customer         │ Customer         │ Customer         │
│ Applications    │ Customer         │ Customer         │ Cloud Provider   │
│ OS & Runtime    │ Customer         │ Cloud Provider   │ Cloud Provider   │
│ Virtualization  │ Cloud Provider   │ Cloud Provider   │ Cloud Provider   │
│ Physical Server │ Cloud Provider   │ Cloud Provider   │ Cloud Provider   │
│ Physical Net    │ Cloud Provider   │ Cloud Provider   │ Cloud Provider   │
└─────────────────┴──────────────────┴──────────────────┴──────────────────┘
```

- **IaaS (Infrastructure as a Service):** Maximum customer control. Amazon EC2, Microsoft Azure VMs, Google Compute Engine.
- **PaaS (Platform as a Service):** Managed environment for developers. AWS Elastic Beanstalk, Heroku.
- **SaaS (Software as a Service):** End-user applications. Microsoft 365, Google Workspace, Salesforce.

---

## 2. Cloud Deployment Models
- **Public Cloud:** Multi-tenant infrastructure owned and operated by third-party provider (AWS, Azure, GCP).
- **Private Cloud:** Infrastructure dedicated exclusively to a single organization (hosted on-premises or off-premises).
- **Hybrid Cloud:** Integrated composition of two or more distinct clouds (e.g., sensitive database on private cloud, web tier in public cloud).
- **Community Cloud:** Infrastructure shared collaboratively by multiple organizations with common compliance or regulatory needs (e.g., healthcare systems, federal agencies).
- **Multi-Cloud:** Utilizing services across multiple distinct cloud providers (e.g., compute on AWS, AI services on GCP) to avoid vendor lock-in.

---

## 3. Microservices, Containers & Serverless
- **Monolithic Architecture:** All components tightly coupled into a single code base and binary.
- **Microservices Architecture:** Application decomposed into small, modular, independently deployable services communicating via REST APIs or gRPC.
- **Containers (Docker):** Lightweight OS-level virtualization sharing the host OS kernel, isolated via namespaces and cgroups. Orchestrated by **Kubernetes**.
- **Serverless Computing (FaaS - Function as a Service):** Developer executes code in response to events (e.g., AWS Lambda, Azure Functions) without managing servers or runtimes.

---

## 4. Virtualization & Security Risks
- **Type 1 Hypervisor (Bare-Metal):** Runs directly on physical hardware (VMware ESXi, Hyper-V, KVM). High performance, enterprise standard.
- **Type 2 Hypervisor (Hosted):** Runs on top of a host operating system (VirtualBox, VMware Workstation).
- **VM Escape:** A critical vulnerability where code running inside a guest VM breaks through hypervisor boundaries to interact with the host OS or other guest VMs.
- **VM Sprawl:** Uncontrolled proliferation of virtual machines without proper inventory, monitoring, or patch management.
"""

    notes["03 - Domain 3 - Security Architecture/3.2 - Securing Infrastructure & Network Design.md"] = """# 3.2 Securing Infrastructure & Network Design

## 1. Network Segmentation & Perimeter Security

```
[ Internet (Untrusted) ]
          │
      [ Firewall ]
          │
  ┌───────┴────────────────────────┐
  │ DMZ (Demilitarized Zone)       │
  │ Web Servers, Reverse Proxies   │
  └───────┬────────────────────────┘
          │
      [ Firewall ]
          │
  ┌───────┴────────────────────────┐
  │ Internal LAN (Trusted)         │
  │ Domain Controllers, Databases  │
  └────────────────────────────────┘
```

- **DMZ (Demilitarized Zone) / Perimeter Network:** A physical or logical subnetwork that exposes an organization's external-facing services (web, DNS, mail) to an untrusted network, isolating internal resources.
- **Extranet:** A private network that allows controlled access from trusted external partners or vendors.
- **Intranet:** Strictly internal corporate network restricted to authenticated company employees.

---

## 2. Network Security Appliances
- **Stateless Firewall:** Filters packets based strictly on static Layer 3/4 rules (source/destination IP, port, protocol) without tracking session state.
- **Stateful Firewall:** Tracks active TCP sessions in a state table, automatically allowing return traffic for established connections.
- **Next-Generation Firewall (NGFW):** Operates up to Layer 7 (Application Layer); inspects application traffic payloads, performs deep packet inspection (DPI), detects malware, and enforces user identity.
- **Web Application Firewall (WAF):** Operates at Layer 7 specifically inspecting HTTP/HTTPS traffic to block web exploits (SQLi, XSS, CSRF). Placed in front of web servers.
- **IDS vs. IPS:**
  - **IDS (Intrusion Detection System):** Passive, out-of-band monitoring via SPAN/mirror port; generates alerts but does NOT block packets directly.
  - **IPS (Intrusion Prevention System):** Active, inline deployment; analyzes traffic in real time and immediately drops malicious packets.

---

## 3. Secure Protocol Master Reference
- **Web:** HTTPS (TCP 443) over TLS 1.3 replaces insecure HTTP (TCP 80).
- **File Transfer:** SFTP (SSH File Transfer Protocol - TCP 22) or FTPS (FTP over TLS - TCP 989/990) replaces cleartext FTP (TCP 20/21).
- **Remote Access:** SSH (TCP 22) replaces cleartext Telnet (TCP 23).
- **Directory Services:** LDAPS (TCP 636) replaces cleartext LDAP (TCP 389).
- **Network Management:** SNMPv3 (UDP 161/162) adds confidentiality (encryption) and authentication over insecure SNMPv1/v2c.
- **Email:** SMTPS (TCP 465/587), IMAPS (TCP 993), POP3S (TCP 995).

---

## 4. Virtual Private Networks (VPNs)
- **Full Tunnel:** All client traffic (corporate and general internet traffic) is routed encrypted through the corporate VPN gateway.
- **Split Tunnel:** Only traffic destined for corporate subnets travels through the encrypted VPN tunnel; personal internet browsing routes directly through local ISP.
- **IPsec (Internet Protocol Security):**
  - **AH (Authentication Header - Protocol 51):** Provides authentication and integrity, but **NO confidentiality (no encryption)**.
  - **ESP (Encapsulating Security Payload - Protocol 50):** Provides **Confidentiality, Integrity, and Authentication**.
  - **Modes:** *Transport Mode* (encrypts only payload) vs. *Tunnel Mode* (encrypts entire original packet including header; used in Site-to-Site VPNs).
"""

    notes["03 - Domain 3 - Security Architecture/3.3 - Data Protection Strategies & Sanitization.md"] = """# 3.3 Data Protection Strategies & Sanitization

## 1. Data States & Encryption Controls

```
┌─────────────────────────────────────────────────────────────────┐
│                       The Three Data States                     │
├─────────────────┬───────────────────────────┬───────────────────┤
│ State           │ Description               │ Primary Defense   │
├─────────────────┼───────────────────────────┼───────────────────┤
│ Data at Rest    │ Stored on physical media  │ AES-256 Full Disk │
│                 │ (HDD, SSD, NAS, backup).  │ (BitLocker, LUKS) │
├─────────────────┼───────────────────────────┼───────────────────┤
│ Data in Transit │ Moving over a network     │ TLS 1.3, IPsec,   │
│                 │ wire or wireless link.    │ SSH / SFTP        │
├─────────────────┼───────────────────────────┼───────────────────┤
│ Data in Use     │ Loaded in RAM, CPU cache, │ Secure Enclaves,  │
│                 │ or process registers.     │ Homomorphic Enc.  │
└─────────────────┴───────────────────────────┴───────────────────┘
```

---

## 2. Data Loss Prevention (DLP)
- **Host-Based DLP (Endpoint DLP):** Software agent installed on user workstations that monitors and blocks unauthorized data copying (e.g., blocking file transfer to USB or copy-pasting SSNs).
- **Network DLP:** Dedicated appliance inspecting outbound network perimeter traffic (HTTP, SMTP, FTP) to alert or block exfiltration of unencrypted sensitive data.
- **Cloud DLP:** Native cloud security service scanning cloud repositories (Google Drive, AWS S3, OneDrive) for unauthorized sharing of confidential data.

---

## 3. Data Obfuscation & Privacy Techniques
- **Tokenization:** Replacing sensitive data (e.g., credit card number) with a non-sensitive random token surrogate mapped in a secure database.
- **Data Masking (Obfuscation):** Concealing parts of sensitive data (e.g., displaying `****-****-****-1234`).
- **Anonymization:** Irreversibly altering personal data so that the individual cannot be identified directly or indirectly.
- **Pseudonymization:** Replacing private identifiers with pseudonyms; can be re-identified with a separate securely stored key.

---

## 4. Media Sanitization & Disposal (NIST SP 800-88)
- **Clearing:** Overwriting storage media with new data (e.g., multi-pass zero filling) to prevent simple recovery via standard software utilities.
- **Purging:** Rendering data recovery impossible using state-of-the-art laboratory techniques:
  - *Degaussing:* Exposing magnetic media (tapes, HDDs) to an intense magnetic field, destroying magnetic domains (Note: Does NOT work on SSDs/flash).
  - *Cryptographic Erase (Crypto-shredding):* Destroying the encryption key used to encrypt the entire drive, rendering stored ciphertext unrecoverable.
- **Destroying:** Physically destroying the media beyond all possible use:
  - Disintegration, incineration, physical shredding, or melting into slag.
"""

    notes["03 - Domain 3 - Security Architecture/3.4 - Resilience, High Availability & Disaster Recovery.md"] = """# 3.4 Resilience, High Availability & Disaster Recovery

## 1. High Availability (HA) & Redundancy
- **Active-Active Clustering:** Multiple servers actively process production workloads simultaneously, sharing load via load balancers.
- **Active-Passive Clustering:** Primary server handles all traffic while secondary standby server monitors health, ready to fail over automatically if primary fails.
- **RAID Configurations:**
  - **RAID 0:** Striping (Speed only; 0 fault tolerance).
  - **RAID 1:** Mirroring (Requires 2 disks; survives 1 disk failure).
  - **RAID 5:** Striping with distributed parity (Minimum 3 disks; survives 1 disk failure).
  - **RAID 6:** Striping with dual parity (Minimum 4 disks; survives 2 disk failures).
  - **RAID 10 (1+0):** Mirrored stripes (Minimum 4 disks; survives up to 2 disk failures if in different mirror sets).

---

## 2. Enterprise Backup Strategies
- **Full Backup:** Copies all data. Longest backup time; fastest restore time (requires only 1 tape/set).
- **Differential Backup:** Copies all data modified since the **last Full backup**. Grows daily until next full backup. Restore requires Full + 1 Differential.
- **Incremental Backup:** Copies only data modified since the **last Full or Incremental backup**. Fastest backup time. Restore requires Full + ALL sequential Increments.
- **3-2-1 Backup Strategy:**
  - Maintain **3** copies of critical data.
  - On **2** different types of storage media.
  - With **1** copy stored offsite or in the cloud.

---

## 3. Recovery Metrics & Disaster Recovery Sites

```
[ Incident Occurs ] ◄──────── Downtime ────────► [ Restored ]
         ▲                                            ▲
         │                                            │
         │◄───────── RTO (Max Downtime) ─────────────►│
         │
    Data Loss Window
         │
         ▼
[ RPO: Max Tolerable Data Loss ]
```

- **RTO (Recovery Time Objective):** The maximum acceptable duration of time that a system can remain offline following a disaster.
- **RPO (Recovery Point Objective):** The maximum acceptable amount of data loss measured backward in time from the moment of disruption.
- **MTBF (Mean Time Between Failures):** The average operating time between system failures (measure of reliability).
- **MTTR (Mean Time to Repair):** The average time required to repair a failed hardware component or system.

### Disaster Recovery Site Comparison:
- **Hot Site:** Fully equipped duplicate datacenter with real-time data replication; nearly instantaneous failover (minutes to hours). Highest cost.
- **Warm Site:** Datacenter equipped with compatible hardware and network links, but requires loading backups and configurations before running (days).
- **Cold Site:** Empty physical facility providing basic power, cooling (HVAC), and network connectivity; requires acquiring and installing hardware from scratch (weeks).
"""

    return notes


def get_domain3_flashcards():
    cards = [
        # 3.1 Cloud & Architecture Models
        (
            "In the Cloud Shared Responsibility Model, what does the customer own in SaaS vs. IaaS?",
            "<b>SaaS:</b> Customer manages only <b>Data and Access/Identities</b> (the provider manages everything else).<br><br><b>IaaS:</b> Customer manages the <b>OS, Applications, Middleware, Runtime, Network Configuration, and Data</b> (provider manages only physical datacenter and virtualization layer).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.1 CloudSecurity"
        ),
        (
            "What is VM Escape and why is it considered a severe hypervisor vulnerability?",
            "A vulnerability where an attacker running code inside a guest virtual machine bypasses isolation to <b>execute code directly on the host operating system</b> or access other guest VMs.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.1 Virtualization"
        ),
        (
            "What is the difference between a Type 1 and Type 2 hypervisor?",
            "<b>Type 1 (Bare-Metal):</b> Runs directly on physical hardware without a host OS (e.g., VMware ESXi, Hyper-V). Enterprise grade.<br><br><b>Type 2 (Hosted):</b> Runs on top of an existing host OS as software (e.g., VirtualBox, VMware Workstation).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.1 Virtualization"
        ),
        (
            "What is Serverless Computing (FaaS)?",
            "A cloud execution model where developers deploy individual functions (e.g., AWS Lambda) triggered by events without provisioning, patching, or managing server infrastructure.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.1 CloudSecurity"
        ),
        # 3.2 Securing Infrastructure & Network Design
        (
            "What is a Demilitarized Zone (DMZ) and what assets belong in it?",
            "A physical or logical subnetwork that acts as a buffer between an untrusted public network (Internet) and a private internal LAN.<br><br>It hosts <b>public-facing services</b> such as Web servers, DNS servers, and Mail proxies.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.2 NetworkArchitecture"
        ),
        (
            "What is the operational difference between an IDS and an IPS?",
            "<b>IDS (Intrusion Detection System):</b> Deployed <i>out-of-band</i> (passive); inspects mirrored traffic and triggers alerts without actively blocking.<br><br><b>IPS (Intrusion Prevention System):</b> Deployed <i>in-line</i>; inspects live traffic and immediately drops malicious packets.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.2 NetworkArchitecture"
        ),
        (
            "What is a Web Application Firewall (WAF) and at which OSI layer does it operate?",
            "A specialized security appliance or service operating at <b>Layer 7 (Application Layer)</b> designed to inspect HTTP/HTTPS traffic to block web vulnerabilities like SQLi, XSS, and CSRF.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.2 NetworkArchitecture"
        ),
        (
            "In IPsec, what is the critical security difference between AH and ESP?",
            "<b>AH (Authentication Header - Protocol 51):</b> Provides authentication and integrity, but <b>NO encryption (no confidentiality)</b>.<br><br><b>ESP (Encapsulating Security Payload - Protocol 50):</b> Provides <b>Confidentiality (encryption)</b>, Integrity, and Authentication.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.2 SecureProtocols"
        ),
        (
            "What is the difference between a Split Tunnel and Full Tunnel VPN?",
            "<b>Full Tunnel:</b> <i>All</i> network traffic (corporate and general web browsing) routes encrypted through the corporate VPN gateway.<br><br><b>Split Tunnel:</b> Only traffic destined for corporate subnets routes through the VPN; normal internet browsing uses the user's local ISP connection.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.2 SecureProtocols"
        ),
        # 3.3 Data Protection Strategies
        (
            "What are the three fundamental data states and what is the primary security control for each?",
            "1. <b>Data at Rest:</b> Stored on media. Control: <i>AES-256 Full Disk Encryption</i>.<br>2. <b>Data in Transit:</b> Traveling across network. Control: <i>TLS 1.3 / IPsec</i>.<br>3. <b>Data in Use:</b> In active memory/CPU. Control: <i>Secure Enclaves / Homomorphic Encryption</i>.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.3 DataProtection"
        ),
        (
            "What is Tokenization and how does it protect sensitive credit card data?",
            "Tokenization replaces sensitive data (e.g., 16-digit PAN) with a randomly generated, non-sensitive token surrogate, storing the actual mapping securely in an isolated token vault.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.3 DataProtection"
        ),
        (
            "According to NIST SP 800-88, what is the difference between Clearing, Purging, and Destroying storage media?",
            "<b>Clearing:</b> Overwriting media with zeros/patterns to prevent standard software recovery tools.<br><b>Purging:</b> Cryptographic erase or degaussing to prevent laboratory-grade forensic recovery.<br><b>Destroying:</b> Physical shredding, incineration, or disintegration.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.3 DataSanitization"
        ),
        (
            "Does degaussing sanitize Solid State Drives (SSDs)?",
            "<b>No.</b> Degaussing disrupts magnetic fields on magnetic media (HDDs, magnetic tapes). SSDs store data using electrical charge in flash cells and must be sanitized via cryptographic erase, ATA secure erase, or physical shredding.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.3 DataSanitization"
        ),
        # 3.4 Resilience & Business Continuity
        (
            "What is the 3-2-1 backup strategy?",
            "Keep <b>3</b> copies of critical data, on <b>2</b> different types of media, with <b>1</b> copy kept offsite or in the cloud.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.4 Resilience"
        ),
        (
            "How does a Differential backup differ from an Incremental backup during restoration?",
            "<b>Differential Restore:</b> Requires the <b>Last Full backup + Only the latest Differential backup</b>.<br><br><b>Incremental Restore:</b> Requires the <b>Last Full backup + ALL sequential Incremental backups</b> taken since that full backup.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.4 Resilience"
        ),
        (
            "Define RTO and RPO.",
            "<b>RTO (Recovery Time Objective):</b> Maximum allowable downtime before business operations must be restored.<br><br><b>RPO (Recovery Point Objective):</b> Maximum allowable data loss measured backward in time from the disruption event.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.4 Resilience"
        ),
        (
            "Compare Hot, Warm, and Cold disaster recovery sites.",
            "<b>Hot Site:</b> Real-time synchronized datacenter ready for near-instant failover (minutes). Most expensive.<br><b>Warm Site:</b> Equipped with hardware and connectivity, but requires restoring recent backups (days).<br><b>Cold Site:</b> Empty building with power and cooling; requires acquiring and configuring all equipment (weeks).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.4 Resilience"
        ),
        # Domain 3 Extra High-Yield Cards
        (
            "What is a Cloud Access Security Broker (CASB) and what are its deployment modes?",
            "A software tool or service positioned between on-premises infrastructure and cloud applications to enforce enterprise security policies (DLP, encryption, access control).<br><br><b>Deployment Modes:</b> Forward Proxy, Reverse Proxy, and API-based (out-of-band inspection).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.1 CloudSecurity"
        ),
        (
            "What is the difference between a TPM and an HSM?",
            "<b>TPM (Trusted Platform Module):</b> A cryptographic microcontroller chip soldered onto a computer's motherboard providing hardware root of trust, measured boot, and disk encryption key storage (BitLocker).<br><br><b>HSM (Hardware Security Module):</b> A high-performance physical appliance or PCIe card used in enterprise datacenters to securely generate, store, and manage high-volume cryptographic keys (e.g., CA root keys).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.2 HardwareSecurity"
        ),
        (
            "Compare Forward Proxy and Reverse Proxy.",
            "<b>Forward Proxy:</b> Sits in front of internal clients to monitor, filter, and cache outbound internet traffic (protects internal users).<br><br><b>Reverse Proxy:</b> Sits in front of internal web servers to inspect inbound external internet traffic, provide SSL/TLS termination, and perform load balancing (protects servers).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.2 NetworkArchitecture"
        ),
        (
            "Explain RAID 0, 1, 5, 6, and 10 in terms of minimum disks and fault tolerance.",
            "• <b>RAID 0 (Striping):</b> Min 2 disks. <b>0 fault tolerance</b> (any disk fails = all data lost).<br>• <b>RAID 1 (Mirroring):</b> Min 2 disks. Survives <b>1 disk failure</b>.<br>• <b>RAID 5 (Striped Parity):</b> Min 3 disks. Survives <b>1 disk failure</b>.<br>• <b>RAID 6 (Dual Parity):</b> Min 4 disks. Survives <b>2 disk failures</b>.<br>• <b>RAID 10 (1+0):</b> Min 4 disks. Survives <b>up to 2 disk failures</b> (1 per mirror set).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.4 Resilience"
        ),
        (
            "What is CSPM vs CWPP in cloud security?",
            "<b>CSPM (Cloud Security Posture Management):</b> Continuously audits cloud configurations, compliance, and misconfigurations across cloud accounts.<br><br><b>CWPP (Cloud Workload Protection Platform):</b> Secures specific running workloads (VMs, containers, serverless functions) against runtime threats.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.1 CloudSecurity"
        ),
        (
            "What is Data Sovereignty?",
            "The legal principle that digital data is subject to the laws and governance structures of the physical nation or jurisdiction where it is collected or stored.",
            "SY0-701 SY0-701::Domain3 SY0-701::3.3 DataProtection"
        ),
        (
            "What is Homomorphic Encryption?",
            "An advanced cryptographic technique allowing computations to be performed directly on <b>ciphertext (encrypted data) without decrypting it first</b>, preserving confidentiality during processing (Data in Use).",
            "SY0-701 SY0-701::Domain3 SY0-701::3.3 DataProtection"
        ),

    ]
    return cards

if __name__ == "__main__":
    print(f"Domain 3: {len(get_domain3_notes())} notes, {len(get_domain3_flashcards())} cards")
