# Video 019: Certificates – X.509, Formats, Wildcards & SAN Types

**Video Link:** [▶️ Watch Video #019 on YouTube](https://www.youtube.com/watch?v=cLa94BZH_9s&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=19)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 03 - Cryptography, PKI, Certificates & Key Exchange|Day 03: Cryptography, PKI, Certificates & Key Exchange]]  
**CompTIA Objective:** **1.4 Explain the importance of using appropriate cryptographic solutions (Certificates).**

---

## 📜 The X.509 Standard Digital Certificate

An **X.509 certificate** is a standardized digital document binding an entity's identity (such as a domain name or organization) to its public key, signed by a trusted Certificate Authority (CA).

### Standard X.509 Certificate Fields:
- **Version:** X.509 version (v3 is standard, introducing custom extensions).
- **Serial Number:** Unique alphanumeric identifier assigned by the issuing CA.
- **Signature Algorithm:** Cipher used by the CA to sign the cert (e.g., `SHA256withRSA`).
- **Issuer:** The CA that verified the applicant and signed the certificate.
- **Validity Period:** Strict `Not Before` and `Not After` calendar dates and timestamps.
- **Subject:** The entity being certified (e.g., `CN=www.example.com, O=Acme Corp, C=US`).
- **Subject Public Key Info:** The applicant's public key and algorithm (RSA 2048/4096 or ECC).
- **Extensions:** Key Usage, Extended Key Usage (EKU), Subject Alternative Name (SAN).

---

## 📁 Certificate File Formats & Extensions

Exam questions test which format to choose when exporting, backing up, or importing certificates:

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                          X.509 CERTIFICATE FILE FORMATS                          │
├─────────────────────────┬──────────────────────────────┬─────────────────────────┤
│     PEM (.pem, .crt)    │          DER (.der)          │   PKCS#12 (.pfx, .p12)  │
├─────────────────────────┼──────────────────────────────┼─────────────────────────┤
│ • Base64 ASCII Text     │ • Binary format              │ • Password-protected    │
│ • Readable in Notepad   │ • Not human readable         │   binary archive        │
│ • Starts with:          │ • Common in Java platforms   │ • Contains BOTH Public  │
│   -----BEGIN CERT-----  │ • Strict binary encoding     │   Cert AND Private Key! │
├─────────────────────────┼──────────────────────────────┼─────────────────────────┤
│   PKCS#7 (.p7b, .p7c)   │          CER (.cer)          │        KEY (.key)       │
├─────────────────────────┼──────────────────────────────┼─────────────────────────┤
│ • Cryptographic Message │ • Generic Windows/Apache     │ • Holds raw private key │
│   Syntax standard       │   certificate extension      │ • Must be guarded with  │
│ • Contains cert chains  │ • Can be encoded as either   │   strict file ACLs      │
│ • NEVER holds priv keys │   PEM (ASCII) or DER (binary)│ • Never shared          │
└─────────────────────────┴──────────────────────────────┴─────────────────────────┘
```

| Format | File Extensions | ASCII or Binary? | Can It Contain the Private Key? | Exam Scenario |
| :--- | :--- | :--- | :--- | :--- |
| **PEM** | `.pem`, `.crt`, `.cer` | **ASCII (Base64)** | Separate `.key` files used | Standard format for Linux, Apache, and Nginx web servers. |
| **DER** | `.der`, `.cer` | **Binary** | No | Common in Java application runtimes and legacy devices. |
| **PKCS#12** | `.pfx`, `.p12` | **Binary** (Password encrypted) | ✅ **YES (Public + Private Key bundle)** | **Migrating SSL certificates** with private keys from one web server to another or backing up server identity. |
| **PKCS#7** | `.p7b`, `.p7c` | **ASCII or Binary** | ❌ **NEVER contains private keys** | Sharing public certificate chains, intermediate CAs, and S/MIME email certs. |

---

## 🏷️ Types of Digital Certificates

```
1. WILDCARD CERTIFICATE (*.domain.com):
   Secures:
   ├── api.domain.com
   ├── mail.domain.com
   └── shop.domain.com
   (Does NOT secure: sub.api.domain.com or otherdomain.com)

2. SUBJECT ALTERNATIVE NAME (SAN / Multi-Domain):
   Secures:
   ├── example.com
   ├── example.net
   ├── portal.internal-corp.com
   └── 192.168.1.100 (IP SAN)
```

### 1. Wildcard Certificates (`*.company.com`)
- Uses an asterisk (`*`) in the Common Name (CN) to secure the base domain and **all first-level subdomains**.
- *Advantage:* Massive administrative savings; one certificate protects unlimited subdomains.
- *Risk:* If the private key is compromised, all subdomains are simultaneously vulnerable. Does not protect nested subdomains (`dev.api.company.com`).

### 2. Subject Alternative Name (SAN) Certificates
- Uses the X.509 `subjectAltName` extension to list multiple distinct Fully Qualified Domain Names (FQDNs), IP addresses, and domain variations on a single certificate.
- Ideal for organizations with multiple domain brands (`brand.com`, `brand.co.uk`, `store-brand.com`).

### 3. Purpose-Specific Certificates
- **Code Signing Certificates:** Digital signatures applied to executable software (`.exe`, scripts) to prove publisher authenticity and prevent OS warning dialogs.
- **Self-Signed Certificates:** Signed by the same entity it certifies (lacks a CA trust chain). Acceptable for internal development and lab testing; generates browser security warnings if deployed publicly.
- **Machine / Computer Certificates:** Assigned to domain workstations for 802.1X corporate Wi-Fi and VPN device authentication.

---

## 🔍 Public Certificate Validation Tiers

Public Commercial CAs offer three tiers of identity validation:

| Validation Tier | Verification Process | Time to Issue | Use Case |
| :--- | :--- | :--- | :--- |
| **Domain Validation (DV)** | CA verifies control over DNS or domain email (`admin@domain.com`). | Minutes (Automated) | Blogs, internal tools, personal sites. Low trust. |
| **Organization Validation (OV)** | CA verifies domain control **plus** checks legal corporate business registry. | 1–3 business days | Enterprise web apps, business e-commerce. Moderate trust. |
| **Extended Validation (EV)** | CA conducts rigorous background vetting, verifies physical address, executive identity, and legal status. | Several business days | High-security financial institutions, banking portals. Maximum trust. |

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *Which format bundles both the public certificate and private key in a password-protected file?* **PKCS#12 (.pfx or .p12)**.
2. *Can a PKCS#7 (.p7b) file store a private key?* **NO.** It stores only public certificates and certificate chains.
3. *What certificate secures `shop.site.com` and `mail.site.com` under one single name?* A **Wildcard Certificate** (`*.site.com`).
4. *What certificate extension secures multiple different top-level domains on one cert?* **Subject Alternative Name (SAN)**.
5. *What certificate type confirms a software binary has not been modified since release?* A **Code Signing Certificate**.
