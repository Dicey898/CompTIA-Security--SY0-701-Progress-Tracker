# Video 007: Zero Trust Architecture – NIST SP 800-207 & Planes

**Video Link:** [▶️ Watch Video #007 on YouTube](https://www.youtube.com/watch?v=zC_Pndpg8-c&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=7)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 01 - Security Controls, CIA Triad & Zero Trust|Day 01: Security Controls, CIA Triad & Zero Trust]]  
**CompTIA Objective:** **1.2 Explain fundamental security concepts (Zero Trust Architecture, Control Plane, Data Plane).**

---

## 🏰 The Death of the Perimeter: Why Zero Trust Emerged
Historically, enterprise cybersecurity relied on the **"Castle-and-Moat" (Perimeter-Based)** security model:
- Everything **outside** the corporate firewall was untrusted (the hostile internet).
- Everything **inside** the corporate physical office or VPN was implicitly trusted (the internal LAN).

### The Flaws of the Castle-and-Moat Model:
1. **Lateral Movement:** Once an adversary breaches the perimeter (via phishing, stolen VPN credentials, or an infected laptop), they face zero internal barriers and can move laterally across subnets to compromise servers, domain controllers, and databases.
2. **The Dissolved Perimeter:** With cloud migrations (IaaS, PaaS, SaaS), remote workforces (WFA/WFH), mobile devices, and third-party API integrations, there is no longer a single physical network boundary.
3. **The Insider Threat:** Malicious or compromised internal employees already sit behind the firewall, rendering perimeter defenses completely ineffective against internal exfiltration.

---

## 🛡️ The Zero Trust Paradigm: "Never Trust, Always Verify"
**Zero Trust Architecture (ZTA)** is an enterprise cybersecurity strategy defined by **NIST Special Publication 800-207**. It treats all networks—including internal corporate LANs—as hostile and inherently untrusted.

### Fundamental Tenets of Zero Trust:
1. **Assume Breach:** Design architecture assuming that adversaries are already inside the network environment.
2. **Verify Explicitly:** Always authenticate, authorize, and assess the risk posture of every access request based on all available context before granting access.
3. **Least Privilege Access:** Grant access strictly on a **Just-in-Time (JIT)** and **Just-Enough-Access (JEA)** basis. Revoke access immediately when the session ends.
4. **Data-Centric Security:** Protect the data itself through end-to-end encryption and microsegmentation, rather than relying on network location.

---

## 🏗️ Architectural Planes & NIST SP 800-207 Components

NIST SP 800-207 bifurcates Zero Trust operations into two distinct functional planes: the **Control Plane** and the **Data Plane**.

```
                           ┌────────────────────────────────────────────────────────┐
                           │                     CONTROL PLANE                      │
                           │   ┌────────────────────────────────────────────────┐   │
                           │   │          POLICY DECISION POINT (PDP)           │   │
                           │   │  ┌──────────────────┐    ┌──────────────────┐  │   │
                           │   │  │  Policy Engine   │<-->│      Policy      │  │   │
                           │   │  │       (PE)       │    │Administrator (PA)│  │   │
                           │   │  └──────────────────┘    └────────┬─────────┘  │   │
                           │   └───────────────────────────────────┼────────────┘   │
                           └───────────────────────────────────────┼────────────────┘
                                                                   │ (Control Commands)
═══════════════════════════════════════════════════════════════════╪══════════════════════════════
                                                                   ▼
                           ┌────────────────────────────────────────────────────────┐
                           │                      DATA PLANE                        │
                           │                                                        │
   [ Subject / Client ] ──>│         [ POLICY ENFORCEMENT POINT (PEP) ]             │──> [ Enterprise Resource ]
   (User, Device, App)     │          (Gateway, Reverse Proxy, Firewall)            │     (Server, Database, Cloud)
                           │                                                        │
                           └────────────────────────────────────────────────────────┘
```

### 1. The Control Plane: Policy Decision Point (PDP)
The Control Plane is responsible for **governance, risk analysis, and access decision-making**. It evaluates incoming requests against policy and issues commands, but does **not** transport the actual application payload.

The PDP consists of two sub-components:
- **Policy Engine (PE):**
  - The **"Brain"** of Zero Trust.
  - Ingests real-time contextual signals: user identity, MFA verification, endpoint security posture (EDR status, OS patch level), IP geolocation, threat intelligence feeds, and behavioral anomaly scores.
  - Evaluates corporate security policy and renders an absolute binary decision: **Allow**, **Deny**, or **Require Step-Up Authentication** (prompt for MFA).
- **Policy Administrator (PA):**
  - The **"Executor"** on the Control Plane.
  - Once the PE decides to allow access, the PA issues dynamic cryptographic control commands to the Policy Enforcement Point (PEP) to establish a secure, ephemeral session between the client and the requested resource.
  - Monitors session state and issues teardown commands when the session expires or if risk conditions change.

### 2. The Data Plane: Policy Enforcement Point (PEP)
- The **"Gatekeeper"** inline on the network.
- Intercepts all traffic between clients and enterprise resources.
- It operates solely on orders received from the Policy Administrator (PA). It terminates unauthorized connections, enforces transport-layer encryption (mTLS), and inspects packets for payload threats.
- *Examples of PEPs:* Next-Generation Firewalls, Cloud Access Security Brokers (CASB), reverse proxies, secure API gateways, and software-defined perimeter (SDP) client agents.

---

## 🔬 Core Zero Trust Capabilities & Concepts

### 1. Continuous Verification
- In traditional setups, authentication occurred once at login (08:00 AM), granting a valid Kerberos ticket or session cookie all day.
- In Zero Trust, authentication and risk evaluation are **continuous throughout the session**. If a user logs in from New York at 09:00 AM, but at 09:15 AM attempts an access from an IP in Russia, or if their endpoint antivirus detects a trojan mid-session, the Policy Engine immediately flags the anomaly and the PEP terminates the connection.

### 2. Context-Aware / Adaptive Authentication
Access decisions evaluate multi-dimensional context rather than static credentials:
- **Identity Posture:** Role, group membership, clearance level.
- **Device Health / Posture:** Is the machine corporate-managed? Is BitLocker enabled? Is the OS patched? Is EDR running without active malware alerts?
- **Environmental Context:** Time of day, geographical location, travel speed (impossible travel alerts), network connection type (secure Wi-Fi vs. untrusted public hotspot).

### 3. Microsegmentation
- Dividing the network and data center into granular, isolated zones down to the level of individual workloads, containers, or virtual machines.
- **East-West Inspection:** Traditional firewalls inspect **North-South** traffic (traffic crossing the perimeter between the internet and internal LAN). Microsegmentation inspects and filters **East-West** traffic (traffic traveling laterally between servers inside the same data center).
- **Limiting Blast Radius:** If an attacker compromises a web frontend, microsegmentation prevents them from jumping across to the payroll database on the same subnet.

---

## 📌 Self-Check Review Questions
1. What are the two functional components that make up the Policy Decision Point (PDP) in NIST SP 800-207?
2. Which plane carries the actual application payload traffic between client and server: the Control Plane or the Data Plane?
3. What is the fundamental difference between North-South traffic and East-West traffic in enterprise security monitoring?
4. How does Zero Trust's *Continuous Verification* concept differ from traditional perimeter-based session management?

