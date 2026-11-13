# Video 004: Non-Repudiation – Digital Signatures & Cryptographic Proof

**Video Link:** [▶️ Watch Video #004 on YouTube](https://www.youtube.com/watch?v=XxnCxPEllMg&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=4)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 01 - Security Controls, CIA Triad & Zero Trust|Day 01: Security Controls, CIA Triad & Zero Trust]]  
**CompTIA Objective:** **1.2 Explain the importance of using appropriate cryptographic solutions and security concepts (Non-repudiation).**

---

## 📜 What is Non-Repudiation?
In both legal and technical contexts, **non-repudiation** is the assurance that an individual or entity **cannot successfully deny** the validity of a contract, message, financial transaction, or digital signature that they originated.

- **To Repudiate:** To reject, disown, or deny having sent or authored something ("I never sent that transfer order!").
- **Non-Repudiation:** Providing irrefutable technical and evidentiary proof of two things:
  1. **Proof of Origin (Authenticity):** The message definitively originated from the specific claimed sender.
  2. **Proof of Integrity:** The message content was not altered, modified, or forged in transit.

---

## 🚫 Why Hashing and Symmetric Encryption CANNOT Provide Non-Repudiation

This is one of the most heavily tested conceptual nuances on the CompTIA Security+ examination:

```
┌───────────────────────────────────────────────┬────────────────────────────────────────────────────────┐
│ Mechanism                                     │ Can It Provide Non-Repudiation?                        │
├───────────────────────────────────────────────┼────────────────────────────────────────────────────────┤
│ Cryptographic Hashing alone (SHA-256)         │ ❌ NO. Anyone who downloads the message can compute    │
│                                               │ the exact same hash. It proves integrity, not origin.   │
├───────────────────────────────────────────────┼────────────────────────────────────────────────────────┤
│ Symmetric Encryption (AES-GCM, shared secret) │ ❌ NO. Both the sender and recipient share the EXACT   │
│                                               │ same secret key. Either party could have created it.  │
├───────────────────────────────────────────────┼────────────────────────────────────────────────────────┤
│ Asymmetric Digital Signatures (PKI)           │ ✅ YES. Only the sender possesses the unique Private   │
│                                               │ Key used to generate the cryptographic signature.      │
└───────────────────────────────────────────────┴────────────────────────────────────────────────────────┘
```

> [!WARNING]
> If Alice and Bob share a symmetric AES key, Alice can send a message saying "Transfer \$10,000". If Bob tries to hold Alice accountable in court, Alice can claim: *"Bob has my shared key too! Bob encrypted that message himself to frame me!"* Because both hold the same key, symmetric encryption can never establish non-repudiation.

---

## 🔐 The Technical Engine of Non-Repudiation: Digital Signatures

Non-repudiation is achieved using **Asymmetric Cryptography** (Public Key Infrastructure - PKI). Asymmetric encryption uses mathematically paired keys:
- **Private Key:** Secret, kept securely by the owner, never shared.
- **Public Key:** Published openly to the world.

### The Step-by-Step Signing & Verification Workflow:

```
                  [ SENDER (Alice) ]                           [ RECIPIENT (Bob) ]
             ┌─────────────────────────┐                  ┌─────────────────────────┐
             │ Message: "Transfer $1K" │                  │ Message: "Transfer $1K" │
             └────────────┬────────────┘                  └────────────┬────────────┘
                          │                                            │
                   Run SHA-256 Hash                             Run SHA-256 Hash
                          │                                            │
                          ▼                                            ▼
                   [ Message Hash ]                             [ Computed Hash ]
                          │                                            │
             Encrypt with ALICE'S PRIVATE KEY                          │
                          │                                            │
                          ▼                                            │
                 [ DIGITAL SIGNATURE ]                                 │
                          │                                            │
           Transmit Message + Signature over network                   │
                          │                                            │
                          └──────────────────────┐                     │
                                                 ▼                     │
                                        Decrypt Signature with         │
                                          ALICE'S PUBLIC KEY           │
                                                 │                     │
                                                 ▼                     ▼
                                          [ Recovered Hash ] <---> [ Computed Hash ]
                                                            EQUAL?
                                                   YES: Non-Repudiation Proven!
```

1. **Hash Creation:** Alice takes the plaintext document and generates a cryptographic hash digest (e.g., SHA-256).
2. **Signature Generation:** Alice encrypts that hash using her **PRIVATE KEY**. This encrypted hash is the **Digital Signature**.
3. **Transmission:** Alice sends the plaintext document along with the digital signature to Bob.
4. **Independent Hash Calculation:** Bob receives the document and computes the SHA-256 hash independently.
5. **Signature Decryption:** Bob decrypts the attached digital signature using Alice's **PUBLIC KEY**, recovering the original hash Alice generated.
6. **Comparison & Verification:**
   - If the decrypted hash matches Bob's computed hash:
     - **Integrity:** Proves not a single character was altered.
     - **Authentication:** Proves only someone possessing Alice's Private Key could have generated the signature.
     - **Non-Repudiation:** Alice cannot deny sending it, because only she holds her Private Key.

---

## ⏱️ Supporting Controls for Legally Binding Non-Repudiation

A digital signature alone may face legal challenges: *"My computer was compromised last week, so someone else signed it with my key!"* To withstand legal scrutiny, organizations deploy supporting controls:

### 1. Cryptographic Time Stamping (RFC 3161)
- What if a private key is revoked on Tuesday, and an attacker signs an agreement on Wednesday claiming it was signed last week?
- **Time Stamping Authorities (TSA):** An independent, trusted third-party server attaches a cryptographically signed timestamp to the document at the exact instant of signing. This mathematically proves the document existed and was signed *before* any key compromise or revocation.

### 2. Centralized, Write-Once-Read-Many (WORM) Audit Logging
- System event logs, authentication transactions, and database query logs must be forwarded immediately to a hardened, append-only SIEM or syslog server.
- Proves what user account executed what transaction, the originating IP address, session ID, and precise timestamp.

### 3. Physical & Environmental Corroboration
- If a high-value wire transfer occurs from a terminal at 02:00 AM, security investigators correlate:
  - Access control vestibule (badge swipe) entry records.
  - Closed-Circuit Television (CCTV) footage of the terminal desk.
  - Biometric fingerprint or facial scans recorded at the terminal keyboard.

---

## 📌 Self-Check Review Questions
1. In a digital signature setup, which key is used to sign the document, and which key is used to verify the signature?
2. Why can't a cryptographic hash (like SHA-256) provide non-repudiation by itself?
3. What is the role of an RFC 3161 Time Stamping Authority (TSA) in non-repudiation?
4. If an email's digital signature verifies successfully, what three core security guarantees are achieved simultaneously?

