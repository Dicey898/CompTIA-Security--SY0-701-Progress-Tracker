# Day 03: Cryptography, PKI, Certificates & Key Exchange

**Navigation:** [[Day 02 - Physical Security, Deception & Change Management|◀ Previous Day]] | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | [[Day 04 - Threat Actors, Vectors & Social Engineering|Next Day ▶]]  
**Exam Alignment:** Domain 1: General Security Concepts • CompTIA Objective: **1.4 Cryptographic Solutions & PKI**

---

## 🎯 Day 03 Goals & Overview
Welcome to Day 03 of your CompTIA Security+ (SY0-701) journey! Today explores the mathematical and structural backbone of modern cybersecurity: **Cryptography and Public Key Infrastructure (PKI)**. You will master symmetric and asymmetric ciphers, the three states of digital data, Diffie-Hellman key exchange and Perfect Forward Secrecy (PFS), hardware cryptographic processors (TPM and HSM), key stretching and post-quantum cryptography, data obfuscation techniques, hashing and digital signatures, blockchain distributed ledgers, and the complete X.509 digital certificate lifecycle.

- [ ] Watch today's assigned Professor Messer YouTube modules (Videos #012 through #019).
- [ ] Review each video's dedicated deep-dive study note in `Day 03 - Deep Dives/`.
- [ ] Read and annotate the core Domain 1 vault note:
  - [[01 - Domain 1 - General Security Concepts/1.4 - Cryptography, PKI & Encryption Solutions|1.4 Cryptography, PKI & Encryption Solutions]]
- [ ] Import and drill today's expanded Anki flashcard deck: `Anki Decks/Daily Decks/Day03_Cryptography_PKI_Certificates__Key_Exchange.tsv` (69 cards).
- [ ] Complete the self-check recall challenge at the bottom of this note.

---

## 📺 Professor Messer Video Modules & Detailed Study Notes

Each video below links directly to its **YouTube stream** (preserving course playlist order) and its corresponding **in-depth study note**:

| Video # | Title & Topic | Watch Video | In-Depth Module Note | Core Focus |
| :---: | :--- | :---: | :--- | :--- |
| **012** | **Public Key Infrastructure (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=xHAMEF7-inQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=12) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 012 - Public Key Infrastructure - CA, RA, CRL & OCSP Stapling\|Video 012 Study Guide]] | Root CA vs Intermediate CA, offline root, RA verification, CSR generation, CRL vs OCSP vs OCSP Stapling, Pinning. |
| **013** | **Encrypting Data (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=jpsc4c7lntw&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=13) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 013 - Encrypting Data - Symmetric vs Asymmetric Ciphers & Data States\|Video 013 Study Guide]] | Data at Rest vs Transit vs Use, FDE (BitLocker), SED, Homomorphic Encryption, AES, ChaCha20, ECB vs CBC vs GCM. |
| **014** | **Key Exchange (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=U6BWn81P5Ec&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=14) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 014 - Key Exchange - Diffie-Hellman, ECDHE & Perfect Forward Secrecy\|Video 014 Study Guide]] | Key distribution problem, Diffie-Hellman (DH), DHE vs ECDHE, Perfect Forward Secrecy (PFS), In-band vs Out-of-band. |
| **015** | **Encryption Technologies (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=u61J0xR_XPU&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=15) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 015 - Encryption Technologies - TPM, HSM, Key Stretching & Post-Quantum\|Video 015 Study Guide]] | TPM (EK, SRK, PCR, Secure Boot) vs HSM appliances, Key Stretching (PBKDF2, bcrypt, scrypt, Argon2), Salt & Pepper, Post-Quantum (Shor's, Grover's, PQC). |
| **016** | **Obfuscation (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=LfuTMzZke4g&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=16) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 016 - Obfuscation - Steganography, Tokenization & Data Masking\|Video 016 Study Guide]] | Steganography (LSB embedding), Tokenization (surrogate tokens, token vault, PCI-DSS scope), Static vs Dynamic data masking. |
| **017** | **Hashing and Digital Signatures (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=EcGmQjl6XEo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=17) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 017 - Hashing and Digital Signatures - SHA-2, SHA-3, HMAC & Non-Repudiation\|Video 017 Study Guide]] | Hash properties (one-way, deterministic, collision-resistant, avalanche), SHA-2 vs SHA-3 vs MD5/SHA-1, HMAC, Digital Signature workflow. |
| **018** | **Blockchain Technology (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=-wqU_2ToP1M&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=18) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 018 - Blockchain Technology - Distributed Ledgers, Immutability & Smart Contracts\|Video 018 Study Guide]] | Distributed Ledger Technology (DLT), cryptographic block linking, immutability, consensus (PoW vs PoS), Smart Contracts, supply chain / SBOM. |
| **019** | **Certificates (1.4)** | [▶️ YouTube](https://www.youtube.com/watch?v=cLa94BZH_9s&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=19) | [[00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 019 - Certificates - X.509, Formats, Wildcards & SAN Types\|Video 019 Study Guide]] | X.509 fields, Formats: PEM, DER, PKCS#12 (.pfx/.p12), PKCS#7 (.p7b), Types: Wildcard (*.domain.com), SAN, Code Signing, DV vs OV vs EV. |

---

## 🧠 High-Yield Concept Synthesis

### 1. Symmetric vs. Asymmetric Master Reference

```
                             ┌──────────────────────────────────────┐
                             │       CRYPTOGRAPHIC ALGORITHMS       │
                             └──────────────────┬───────────────────┘
                     ┌──────────────────────────┴──────────────────────────┐
                     ▼                                                     ▼
       ┌───────────────────────────┐                         ┌───────────────────────────┐
       │         SYMMETRIC         │                         │        ASYMMETRIC         │
       │    (Single Shared Key)    │                         │   (Public/Private Pair)   │
       ├───────────────────────────┤                         ├───────────────────────────┤
       │ • 1 Secret Key            │                         │ • 2 Mathematically Paired │
       │ • Ultra-fast, low CPU     │                         │   Keys (Public + Private) │
       │ • Bulk Data Encryption    │                         │ • Slower, high CPU compute│
       │ • AES, ChaCha20, 3DES     │                         │ • Key Exchange, Signatures│
       │ • No non-repudiation      │                         │ • RSA, ECC, Diffie-Hellman│
       └─────────────┬─────────────┘                         └───────────────────────────┘
                     ▼
       ┌───────────────────────────┐
       │    BLOCK CIPHER MODES     │
       ├───────────────────────────┤
       │ • GCM: AEAD, Fast, Gold   │
       │ • ECB: INSECURE, Patterns │
       │ • CBC: IV, Sequential     │
       │ • CTR: Counter, Parallel  │
       └───────────────────────────┘
```

- **Advanced Encryption Standard (AES):** Symmetric block cipher with **128-bit block size** supporting **128, 192, and 256-bit** keys.
- **Elliptic Curve Cryptography (ECC):** Asymmetric cipher using algebraic elliptic curves. Provides equivalent cryptographic security to RSA with **vastly smaller keys** (e.g., 256-bit ECC ≈ 3072-bit RSA), making it the gold standard for mobile devices and smart cards.
- **Galois/Counter Mode (GCM):** Modern symmetric mode delivering **Authenticated Encryption with Associated Data (AEAD)**; provides both confidentiality and data integrity in one parallelized pass.
- **Electronic Codebook (ECB):** **Vulnerable.** Encrypts identical plaintext blocks into identical ciphertext blocks, preserving visual and structural patterns.

---

### 2. The PKI Trust Hierarchy & Revocation Mechanics

```
[ Root CA (Kept Offline in Safe) ] ──► Signs ──► [ Intermediate CA (Online) ] ──► Issues ──► [ End-Entity Cert (Server) ]
```

| Mechanism | Speed & Operation | Privacy & Scalability Impact | Exam Rule |
| :--- | :--- | :--- | :--- |
| **CRL** | Periodically published static list of revoked serials. | Latency gap between publication cycles; large downloads degrade browser performance. | Simple to configure; cannot provide real-time revocation. |
| **OCSP** | Interactive, real-time query to CA responder. | Real-time status; however, creates CA server bottleneck and leaks user browsing history to CA. | Replaced by OCSP Stapling in modern deployments. |
| **OCSP Stapling** | Web server queries CA periodically and **staples** the signed timestamped response to TLS handshake. | Eliminates CA query load; protects client browsing privacy; zero client-side latency. | **Exam Favorite:** Solves both CRL latency and OCSP privacy/load problems. |

---

### 3. Key Exchange & Perfect Forward Secrecy (PFS)

```
Static RSA Key Exchange (Vulnerable):
Adversary Records Traffic ──► Steals Server Private Key (Years Later) ──► Decrypts ALL Past Sessions!

ECDHE Key Exchange (Perfect Forward Secrecy):
Adversary Records Traffic ──► Steals Server Private Key (Years Later) ──► CANNOT Decrypt Past Sessions!
                              (Ephemeral keys deleted immediately after session termination)
```

- **Diffie-Hellman (DH):** Enables two parties with no prior secret to securely establish a shared symmetric session key over an untrusted network.
- **Ephemeral Keys (DHE / ECDHE):** Unique, temporary key pairs generated for each individual session and discarded immediately afterward.
- **Perfect Forward Secrecy (PFS):** Guarantees that future compromise of a server's long-term private key will **not** compromise historical recorded communications.

---

### 4. Digital Signature Workflow (Non-Repudiation)

```
1. SIGNING (Sender / Alice):
   [ Document ] ──► SHA-256 Hash ──► Encrypt with ALICE'S PRIVATE KEY ──► [ Digital Signature ]

2. VERIFICATION (Recipient / Bob):
   [ Received Document ] ──► Compute SHA-256 Hash ───────┐
                                                         ├── Equal? ──► YES: Proven!
   [ Digital Signature ] ──► Decrypt with ALICE'S PUBKEY ──┘
```

- **Three Guarantees:** Proves **Integrity** (hash match), **Authentication** (proves sender's private key), and **Non-Repudiation** (sender cannot deny origination).
- **HMAC vs. Digital Signature:**
  - **HMAC:** Uses a shared secret key + hash. Proves Integrity + Authentication, but **NO Non-Repudiation** (both parties hold the secret key).
  - **Digital Signature:** Uses asymmetric keys (Private signs, Public verifies). Proves Integrity + Authentication + **Non-Repudiation**.

---

### 5. X.509 Certificate Formats & Types Quick Matrix

| Format | Extension | Type | Stores Private Key? | Typical Exam Use Case |
| :--- | :--- | :--- | :---: | :--- |
| **PEM** | `.pem`, `.crt`, `.cer` | Base64 ASCII | Separate `.key` file | Standard Apache, Nginx, and Linux server certificates. |
| **DER** | `.der` | Binary | ❌ No | Java application runtimes and legacy devices. |
| **PKCS#12** | `.pfx`, `.p12` | Password Binary | ✅ **YES (Public + Private Bundle)** | Migrating certificates and private keys between servers or taking backups. |
| **PKCS#7** | `.p7b` | ASCII / Binary | ❌ **NEVER (Public Certs only)** | Distributing public certificate chains and intermediate CAs. |

- **Wildcard Certificate (`*.domain.com`):** Secures base domain and all immediate subdomains (`shop.domain.com`, `mail.domain.com`).
- **Subject Alternative Name (SAN):** Secures multiple distinct Fully Qualified Domain Names (FQDNs) and IP addresses on a single certificate.
- **Certificate Tiers:** **Domain Validation (DV)** (automated DNS/email verification) $\to$ **Organization Validation (OV)** (legal business entity check) $\to$ **Extended Validation (EV)** (rigorous physical and legal background vetting).

---

### 6. Hardware Cryptography, Obfuscation & Quantum Threat

- **TPM (Trusted Platform Module):** Motherboard crypto microchip providing hardware root of trust, Secure Boot verification (PCR hashes), and BitLocker master key storage.
- **HSM (Hardware Security Module):** Dedicated enterprise appliance for high-throughput CA root key storage, tamper-resistant self-zeroing memory, and payment cryptographic processing.
- **Steganography:** Hides secret data within ordinary media files using **Least Significant Bit (LSB)** insertion.
- **Tokenization:** Replaces sensitive data (e.g., credit card PAN) with random surrogate tokens mapped via a secure **Token Vault**, dramatically shrinking PCI-DSS audit scope.
- **Data Masking:** **Static** permanently alters copied datasets for dev/test; **Dynamic** visual masks data on-the-fly (`****-1234`) based on user role.
- **Key Stretching:** **Argon2**, **bcrypt**, **scrypt**, and **PBKDF2** repeatedly hash passwords across thousands of iterations with a unique **Salt** to neutralize GPU brute-force and rainbow table attacks.
- **Post-Quantum Cryptography (PQC):** **Shor's algorithm** threatens to break RSA, DH, and ECC; NIST standardized **Lattice-Based Cryptography** (ML-KEM / ML-DSA) and recommends **AES-256** to remain secure against **Grover's algorithm**.

---

## 🗃️ Today's Anki Flashcard Deck
- **File:** `Anki Decks/Daily Decks/Day03_Cryptography_PKI_Certificates__Key_Exchange.tsv`
- **Card Count:** 69 high-yield cards
- **Anki Tag Filter:** `tag:SY0-701::Day03`

### Sample Flashcards Preview:
1. *What are the three fundamental states of digital data?*
2. *What is Homomorphic Encryption?*
3. *Why is Electronic Codebook (ECB) cipher mode prohibited in secure communications?*
4. *What problem does OCSP Stapling solve?*
5. *Which certificate file format bundles both the public certificate and the private key in a password-protected file?*
6. *How does Shor's Algorithm threaten modern asymmetric cryptography?*

---

## 🧠 End-of-Day Knowledge Challenge
Before moving to Day 04, test your mastery on these scenario recall questions:
1. *An enterprise web server experiences severe TLS handshake latency because thousands of client browsers independently query the external CA. Which PKI enhancement directly eliminates this bottleneck while simultaneously preserving user browsing privacy?*
2. *A developer needs to export an SSL certificate from an older web server and import it onto a newly deployed load balancer, including the private key. Which file format (.pem, .der, .pfx, or .p7b) must they use?*
3. *Why does static RSA key exchange fail to provide Perfect Forward Secrecy (PFS), whereas Ephemeral Diffie-Hellman (ECDHE) guarantees it?*
4. *How does Tokenization differ from Encryption regarding mathematical reversibility and PCI-DSS audit scope?*
5. *Which quantum computing algorithm is capable of completely breaking RSA and ECC ciphers, and what mathematical property does it exploit?*
6. *In a digital signature, which specific key is used to generate the signature, and which key is used to verify it?*
