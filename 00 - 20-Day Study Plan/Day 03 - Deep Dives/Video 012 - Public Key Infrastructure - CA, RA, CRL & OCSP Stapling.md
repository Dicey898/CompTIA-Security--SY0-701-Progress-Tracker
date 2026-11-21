# Video 012: Public Key Infrastructure – CA, RA, CRL & OCSP Stapling

**Video Link:** [▶️ Watch Video #012 on YouTube](https://www.youtube.com/watch?v=xHAMEF7-inQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=12)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 03 - Cryptography, PKI, Certificates & Key Exchange|Day 03: Cryptography, PKI, Certificates & Key Exchange]]  
**CompTIA Objective:** **1.4 Explain the importance of using appropriate cryptographic solutions (Public Key Infrastructure - PKI).**

---

## 🏛️ What is Public Key Infrastructure (PKI)?

**Public Key Infrastructure (PKI)** is a comprehensive framework consisting of hardware, software, security policies, personnel, and administrative procedures required to create, manage, distribute, use, store, and revoke **digital certificates** and manage public-key cryptography.

### The Problem PKI Solves: The Impersonator Dilemma
Asymmetric cryptography allows anyone to publish a public key. However, without PKI, how does Bob know that a public key claiming to belong to `bank.com` actually belongs to the bank and not to an active Man-in-the-Middle (MitM) attacker?
- **PKI binds a public key to a verified identity** (a person, server, or organization) through a cryptographically signed document called a **Digital Certificate** issued by a mutually trusted third party.

---

## 🏗️ Core Architectural Components of PKI

```
                     ┌───────────────────────────────────┐
                     │    ROOT CERTIFICATE AUTHORITY     │
                     │  (Root CA - Stored Offline Safe)  │
                     └─────────────────┬─────────────────┘
                                       │ Signs Intermediate Certs
                                       ▼
                     ┌───────────────────────────────────┐
                     │     INTERMEDIATE CA (Sub-CA)      │
                     │    (Online Issuing Authority)     │
                     └─────────────────┬─────────────────┘
                                       │ Issues End-Entity Certs
                        ┌──────────────┴──────────────┐
                        ▼                             ▼
       ┌─────────────────────────────────┐   ┌─────────────────────────────────┐
       │   REGISTRATION AUTHORITY (RA)   │   │  VALIDATION SERVICES (CRL/OCSP) │
       │  • Verifies Applicant Identity  │   │  • Publishes Revoked Serials    │
       │  • Approves / Rejects Requests  │   │  • Real-Time Status Responses   │
       └────────────────┬────────────────┘   └─────────────────────────────────┘
                        │ Approved CSR
                        ▼
       ┌─────────────────────────────────┐
       │   END ENTITY (Subject / User)   │
       │  • Web Server (TLS / HTTPS)     │
       │  • VPN Gateway / S/MIME Email   │
       └─────────────────────────────────┘
```

### 1. Certificate Authority (CA)
- **Role:** The trusted cornerstone of PKI. The CA cryptographically issues, signs, and revokes digital certificates.
- **Root CA vs. Intermediate CA:**
  - **Root CA:** The top of the trust hierarchy holding the master self-signed root certificate. Because compromise of the Root CA collapses the entire trust chain, best practice dictates that the **Root CA is kept completely OFFLINE and air-gapped** in a physical vault.
  - **Intermediate CA (Subordinate CA):** Delegated by the Root CA to handle day-to-day certificate issuance, renewal, and signing. If an intermediate CA is compromised, only its branch is revoked, while the Root CA remains secure.

### 2. Registration Authority (RA)
- **Role:** The "front office" verifier. The RA validates the identity and legitimacy of individuals or systems requesting a certificate.
- **Key Note:** The RA **does not sign or issue certificates**; it inspects credentials, domain ownership, and identity proofs, then forwards the approved request to the CA.

### 3. Certificate Signing Request (CSR)
- To obtain a certificate, an applicant generates a **public/private key pair** on their local server.
- The applicant packages the **Public Key**, Fully Qualified Domain Name (FQDN), organization name, and contact details into a **CSR** (PKCS#10 format) and submits it to the RA/CA.
- **Crucial Rule:** The applicant's **Private Key NEVER leaves the local server**.

---

## 🚫 Certificate Revocation: CRL vs. OCSP vs. OCSP Stapling

When a certificate's private key is compromised, an employee leaves, or a domain is transferred before expiration, the certificate must be **revoked immediately**.

| Revocation Mechanism | RFC Standard | Mechanism & Architecture | Strengths | Weaknesses & Exam Traps |
| :--- | :--- | :--- | :--- | :--- |
| **Certificate Revocation List (CRL)** | RFC 5280 | A flat list of revoked certificate serial numbers signed and published periodically by the CA. | Simple to host; cached locally by clients. | **Latency Gap:** Clients don't know a cert is revoked until the next download cycle. **Bandwidth:** As lists grow large, downloads slow browser performance. |
| **Online Certificate Status Protocol (OCSP)** | RFC 6960 | An interactive real-time query where the client sends the certificate serial number to an online CA responder. | Real-time immediate revocation lookup; small packet payloads. | **CA Bottleneck:** CAs must handle millions of queries. **Privacy Leak:** The CA learns every website the client visits. |
| **OCSP Stapling** | RFC 6066 | The **web server itself** queries the CA responder periodically (e.g., hourly), caches the CA's signed timestamped response, and **staples it directly into the initial TLS handshake** to the client. | Eliminates CA query overload; protects client browsing privacy; eliminates handshake latency. | Requires modern web server support and valid time-stamped CA caching. |

```
Standard OCSP (Client-to-CA):
Client ───────────► Web Server (Presents Cert)
Client ───────────► CA OCSP Responder (Is this valid?) ──► CA Overload & Privacy Leak!

OCSP Stapling (Server-to-CA):
Web Server ───────► CA OCSP Responder (Periodic query & time-stamped sign)
Client ───────────► Web Server (Hands client Cert + Stapled Time-Stamped OCSP Proof)
```

> [!IMPORTANT]
> **OCSP Stapling** is one of the highest-yield PKI questions on the exam. Remember the two primary benefits:
> 1. **Privacy:** The CA no longer tracks which users visit which websites.
> 2. **Scalability & Speed:** Removes the requirement for every individual client browser to perform a separate DNS/HTTP query to the CA responder.

---

## 🌐 Trust Models & Chain of Trust

### 1. Hierarchical Trust Model
- A tree-like structure starting from a single Root CA branching down to Intermediate CAs and leaf certificates. This is the model used by web browsers and operating systems (Trusted Root Certification Authorities store).

### 2. Cross-Certification & Bridge CA
- Two distinct organizations (e.g., Company A and Company B during a merger) configure their CAs to trust one another's issued certificates via mutual cross-signing.
- A **Bridge CA** acts as a central hub connecting disparate PKI environments without requiring mesh point-to-point cross-certificates.

### 3. Web of Trust (WoT)
- Decentralized peer-to-peer trust model historically popularized by PGP/GPG. Participants sign each other's public keys based on personal verification. Does not use centralized CAs.

---

## 📌 Certificate Pinning & Certificate Transparency

- **Certificate / Key Pinning:** A security technique where an application (e.g., a mobile banking app) hardcodes the expected public key or certificate of its backend server. Even if an attacker installs a malicious root CA on the mobile device, connection to the spoofed server fails because the pinned key does not match.
- **Certificate Transparency (CT):** A public, append-only, cryptographically audited framework of logs recording all issued SSL/TLS certificates. CT logs allow domain owners to detect fraudulent certificates issued for their domain by rogue or compromised CAs.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *Who signs the certificate?* The **Certificate Authority (CA)**, not the RA.
2. *Where is the private key generated during a CSR?* On the **local client/server requesting the certificate**, never by the CA.
3. *Why keep the Root CA offline?* To protect against network compromise; it is only powered on to sign new Intermediate CAs.
4. *What solves CRL latency and OCSP privacy concerns?* **OCSP Stapling**.
