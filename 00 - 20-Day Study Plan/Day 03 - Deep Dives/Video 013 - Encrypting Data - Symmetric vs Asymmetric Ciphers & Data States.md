# Video 013: Encrypting Data – Symmetric vs Asymmetric Ciphers & Data States

**Video Link:** [▶️ Watch Video #013 on YouTube](https://www.youtube.com/watch?v=jpsc4c7lntw&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=13)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 03 - Cryptography, PKI, Certificates & Key Exchange|Day 03: Cryptography, PKI, Certificates & Key Exchange]]  
**CompTIA Objective:** **1.4 Explain the importance of using appropriate cryptographic solutions (Encrypting Data).**

---

## 📦 The Three States of Digital Data

Information exists in three distinct states across modern enterprise architectures. Securing data requires deploying appropriate cryptographic controls tailored to each state:

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                             THE THREE DATA STATES                                │
├─────────────────────────┬──────────────────────────────┬─────────────────────────┤
│    1. DATA AT REST      │      2. DATA IN TRANSIT      │     3. DATA IN USE      │
│  (Storage / Inactive)   │     (Network / In Motion)    │   (Memory / Processing) │
├─────────────────────────┼──────────────────────────────┼─────────────────────────┤
│ • NVMe SSDs, HDDs       │ • TLS 1.3 / HTTPS web traffic│ • System RAM            │
│ • SAN / NAS appliances  │ • IPsec VPN tunnels          │ • CPU Registers & Cache │
│ • Cloud S3 / Blob stores│ • SSH / SFTP remote sessions │ • Application Runtime   │
│ • Database tables       │ • 802.1AE MACsec LAN frames  │ • Kernel Buffers        │
├─────────────────────────┼──────────────────────────────┼─────────────────────────┤
│ Primary Protections:    │ Primary Protections:         │ Primary Protections:    │
│ • AES-256 Full Disk     │ • TLS 1.3, IPsec, SSH        │ • Enclave computing     │
│   (BitLocker, FileVault)│ • Modern cipher suites       │ • Homomorphic Encryption│
│ • Database TDE & KMS    │ • Mutual TLS (mTLS)          │ • Memory encryption     │
└─────────────────────────┴──────────────────────────────┴─────────────────────────┘
```

### 1. Data at Rest Protections
- **Full Disk Encryption (FDE):** Encrypts the entire physical storage volume, including OS and swap files (e.g., BitLocker with TPM, LUKS on Linux, FileVault on macOS). Protects against physical theft of drives.
- **Self-Encrypting Drives (SED):** Hard drives and SSDs with dedicated onboard cryptographic hardware performing transparent full disk encryption according to OPAL standards.
- **Database Encryption:** Transparent Data Encryption (TDE) encrypts database data files at rest; column/field-level encryption protects specific high-risk fields (e.g., SSN, credit cards).

### 2. Data in Transit Protections
- Enforces confidentiality and integrity while data moves across untrusted networks.
- Uses **Transport Layer Security (TLS 1.3)**, **IPsec (ESP mode)**, and **SSH**.

### 3. Data in Use Protections
- The most vulnerable state: traditional CPUs must decrypt data into plaintext system RAM to execute operations on it.
- **Secure Enclaves (Confidential Computing):** Isolated hardware execution environments (e.g., Intel SGX, AMD SEV) preventing even rogue root/admin processes from inspecting memory.
- **Homomorphic Encryption:** An advanced cryptographic technology allowing mathematical computations to be executed directly on **encrypted data** without decrypting it first. The output of the calculation, once decrypted by the keyholder, matches the result as if the operation had been done on plaintext!

---

## ⚖️ Symmetric vs. Asymmetric Encryption

```
                    ┌───────────────────────────────┐
                    │     CRYPTOGRAPHIC CIPHERS     │
                    └───────────────┬───────────────┘
                     ┌──────────────┴──────────────┐
                     ▼                             ▼
       ┌───────────────────────────┐ ┌───────────────────────────┐
       │   SYMMETRIC ENCRYPTION    │ │   ASYMMETRIC ENCRYPTION   │
       │    (Single Shared Key)    │ │    (Public/Private Pair)  │
       ├───────────────────────────┤ ├───────────────────────────┤
       │ • 1 Key encrypts &        │ │ • Public Key encrypts /   │
       │   decrypts                │ │   verifies signatures     │
       │ • Extremely fast          │ │ • Private Key decrypts /  │
       │ • Low CPU overhead        │ │   creates signatures      │
       │ • Ideal for bulk data     │ │ • Computationally slow    │
       │ • Problem: Key exchange   │ │ • Solves key distribution │
       │ • No non-repudiation      │ │ • Provides non-repudiation│
       └───────────────────────────┘ └───────────────────────────┘
```

| Feature | Symmetric Encryption | Asymmetric Encryption |
| :--- | :--- | :--- |
| **Keys Used** | **1 shared secret key** for both encryption and decryption. | **2 mathematically paired keys**: Public (open) and Private (secret). |
| **Speed & Overhead** | Extremely fast; minimal computational latency. | Computationally intensive; orders of magnitude slower. |
| **Scalability ($N$ users)** | Poor key management: Requires $\frac{N(N-1)}{2}$ unique keys. | High scalability: Requires $2N$ keys total across the system. |
| **Primary Use Cases** | Bulk data encryption (FDE, database storage, TLS session data payloads). | Key exchange, digital signatures, identity authentication. |
| **Standard Algorithms** | **AES** (128, 192, 256 bits), **ChaCha20**, **3DES**, **Blowfish**, **Twofish**. | **RSA** (2048–4096 bits), **ECC** (256–384 bits), **Diffie-Hellman**. |

---

## 🧱 Block Ciphers vs. Stream Ciphers

### 1. Block Ciphers
- Divide plaintext into fixed-size chunks (blocks) and encrypt each block individually.
- **AES (Advanced Encryption Standard):** The worldwide standard block cipher. Operates on **128-bit blocks** regardless of key size (supports 128, 192, or 256-bit keys).
- **DES / 3DES:** Legacy block ciphers operating on 64-bit blocks. DES (56-bit key) is insecure; 3DES (168-bit key) is deprecated due to slow performance.

### 2. Stream Ciphers
- Encrypt data bit-by-bit or byte-by-byte in real time using a pseudo-random keystream generated with an Initialization Vector (IV).
- **ChaCha20:** Modern, ultra-fast stream cipher used extensively in TLS 1.3, WireGuard VPN, and mobile devices lacking hardware AES acceleration.
- **RC4:** Legacy stream cipher (used in WEP and early SSL); now completely deprecated due to cryptographic biases.

---

## 🔄 Block Cipher Modes of Operation

How a block cipher handles multiple blocks of data has massive security implications:

```
1. Electronic Codebook (ECB) - VULNERABLE TO PATTERNS:
   [ Plaintext Block 1 ] ──► [ Encrypt with Key ] ──► [ Ciphertext Block 1 ]
   [ Plaintext Block 1 ] ──► [ Encrypt with Key ] ──► [ Ciphertext Block 1 ]  <-- IDENTICAL OUTPUT!

2. Galois/Counter Mode (GCM) - AUTHENTICATED ENCRYPTION (AEAD):
   [ Counter 1 ] ──► [ Encrypt ] ⊕ [ Plaintext 1 ] ──► [ Ciphertext 1 ] ──┐
   [ Counter 2 ] ──► [ Encrypt ] ⊕ [ Plaintext 2 ] ──► [ Ciphertext 2 ] ──┼──► [ Authentication Tag (GHASH) ]
```

| Cipher Mode | Full Name | How It Operates | Security Status & Exam Focus |
| :--- | :--- | :--- | :--- |
| **ECB** | Electronic Codebook | Encrypts each 128-bit block independently with the same key. | ❌ **Severely Vulnerable.** Identical plaintext blocks produce **identical ciphertext blocks**. Leaks structural patterns (the famous "ECB Penguin" image). Never use in production! |
| **CBC** | Cipher Block Chaining | XORs each plaintext block with the previous ciphertext block before encryption; uses an Initialization Vector (IV) for the first block. | ⚠️ **Legacy/Secure but slow.** Errors propagate. Must be processed sequentially (cannot be parallelized). |
| **CTR** | Counter Mode | Generates a keystream by encrypting sequential counter values, converting the block cipher into a stream cipher. | ✅ Fast and can be parallelized across multi-core processors. |
| **GCM** | Galois/Counter Mode | Combines Counter mode encryption with Galois multiplication authentication tag. | 🏆 **Gold Standard in Modern TLS.** Provides **Authenticated Encryption with Associated Data (AEAD)**: guarantees Confidentiality, Integrity, and Authenticity in one parallelized pass. |

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *Which cipher mode provides AEAD (encryption + integrity)?* **Galois/Counter Mode (GCM)**.
2. *Why is ECB mode never recommended?* It encrypts identical plaintext blocks into identical ciphertext blocks, preserving visual and structural patterns.
3. *What is the block size of AES?* Always **128 bits**, regardless of whether the key is 128, 192, or 256 bits.
4. *What technology allows math operations on encrypted data without decrypting?* **Homomorphic Encryption**.
