# Video 017: Hashing and Digital Signatures – SHA-2, SHA-3, HMAC & Non-Repudiation

**Video Link:** [▶️ Watch Video #017 on YouTube](https://www.youtube.com/watch?v=EcGmQjl6XEo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=17)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 03 - Cryptography, PKI, Certificates & Key Exchange|Day 03: Cryptography, PKI, Certificates & Key Exchange]]  
**CompTIA Objective:** **1.4 Explain the importance of using appropriate cryptographic solutions (Hashing & Digital Signatures).**

---

## ⚡ What is Cryptographic Hashing?

A **cryptographic hash function** is a mathematical one-way algorithm that takes an input string of arbitrary length (from a single character to a multi-terabyte disk image) and transforms it into a unique, fixed-length alphanumeric string known as a **hash digest** or **checksum**.

```
    [ Arbitrary Input Data ]  ──────────►  [ Cryptographic Hash Function ]  ──────────►  [ Fixed-Length Digest ]
"Security+" (9 characters)    ──────────►              SHA-256              ──────────►  ba7816bf8f01cfea414... (256 bits)
10 GB Operating System ISO    ──────────►              SHA-256              ──────────►  a3f5c9e2b012871ad98... (256 bits)
```

### The Four Essential Properties of a Cryptographic Hash:
1. **One-Way (Pre-image Resistance):** Given a digest $H$, it is mathematically impossible to reverse the function to discover original message $M$.
2. **Deterministic:** The exact same input will **always** produce the identical hash output every single time.
3. **Collision Resistance:** It must be computationally infeasible to find any two different inputs $A$ and $B$ that produce the identical hash digest ($H(A) = H(B)$).
4. **Avalanche Effect:** Changing even a single bit in the input data results in a drastically different (typically 50%+ of bits flipped) digest output.

---

## 📊 Hashing Algorithm Comparison & Deprecation Status

| Algorithm | Digest Length | Collision Status | Exam & Industry Guidance |
| :--- | :--- | :--- | :--- |
| **MD5** | 128 bits | ❌ **BROKEN.** Collisions can be generated in seconds. | Deprecated. Never use for security, passwords, or signatures (acceptable only for non-security checksums). |
| **SHA-1** | 160 bits | ❌ **BROKEN.** Practical collision demonstrated (SHAttered attack). | Deprecated by NIST, browsers, and operating systems. |
| **SHA-2** | 224, 256, 384, 512 bits | ✅ **SECURE.** Worldwide industry standard. | **SHA-256** and **SHA-512** are gold standards for TLS certificates, digital signatures, and blockchain. |
| **SHA-3** | 224, 256, 384, 512 bits | ✅ **SECURE.** Keccak sponge construction. | Independent mathematical structure designed as an alternative if SHA-2 is ever compromised. |

---

## 🔑 HMAC: Hashing with Authentication

While a standard hash guarantees **Integrity**, it provides **zero Origin Authentication**. If Mallory intercepts a message, alters the plaintext, recalculates a new SHA-256 hash, and forwards it to Bob, Bob's hash will match Mallory's fake message!

### Hash-based Message Authentication Code (HMAC - RFC 2104)
- **Mechanism:** Combines a cryptographic hash function (e.g., SHA-256) with a **shared secret key**.
- **HMAC Formula:** $\text{HMAC}(K, M) = H\big((K \oplus \text{opad}) \parallel H((K \oplus \text{ipad}) \parallel M)\big)$
- **Guarantees:**
  - **Integrity:** The message was not tampered with.
  - **Data Origin Authenticity:** Proves the sender holds the secret shared key.
  - *Limitation:* Does **not** provide Non-Repudiation (because both parties share the same secret key).

---

## ✍️ Digital Signatures: The Mechanics of Non-Repudiation

To achieve **Integrity, Authentication, and Non-Repudiation** simultaneously, cryptography couples hashing with **Asymmetric Public Key Infrastructure (PKI)**:

```
                           [ SIGNING (Sender / Alice) ]
         ┌───────────────────────────────┐
         │ Plaintext Document: "Contract"│
         └───────────────┬───────────────┘
                         │
                  Run SHA-256 Hash
                         │
                         ▼
                  [ Document Hash ]
                         │
             Encrypt with ALICE'S PRIVATE KEY
                         │
                         ▼
                [ DIGITAL SIGNATURE ]
                         │
          Transmit: Document + Digital Signature
                         │
                         ▼
                         
                         
                         
                          [ VERIFICATION (Recipient / Bob) ]
         ┌───────────────────────────────┐
         │ Received Document: "Contract" │
         └───────────────┬───────────────┘
                         │
                  Run SHA-256 Hash
                         │
                         ▼
                [ Bob's Computed Hash ] ◄──────────────┐
                                                       │
                                                    EQUAL?
                                                  YES: Proven!
                                                       │
         ┌───────────────────────────────┐             │
         │  Received Digital Signature   │             │
         └───────────────┬───────────────┘             │
                         │                             │
             Decrypt with ALICE'S PUBLIC KEY           │
                         │                             │
                         ▼                             │
                [ Decrypted Hash ] ────────────────────┘
```

### The Three Guarantees of a Digital Signature:
1. **Integrity:** If a single comma was altered in the document, Bob's computed hash will not match the decrypted hash.
2. **Authentication:** Only Alice's corresponding **Public Key** could decrypt the signature, proving it was created using Alice's secret **Private Key**.
3. **Non-Repudiation:** Alice cannot deny signing the contract, because only she holds custody of her Private Key.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *Which key encrypts a digital signature?* The **Sender's Private Key**.
2. *Which key verifies a digital signature?* The **Sender's Public Key**.
3. *What is the difference between a hash and an HMAC?* A hash proves **Integrity** only; an HMAC uses a shared secret to prove both **Integrity AND Authenticity**.
4. *What property ensures a small change in plaintext completely changes the hash?* The **Avalanche Effect**.
5. *Why is MD5 prohibited in modern security architectures?* It is susceptible to **collision attacks** where two different files produce the identical hash.
