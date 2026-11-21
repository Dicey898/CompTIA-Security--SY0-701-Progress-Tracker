# Video 015: Encryption Technologies – TPM, HSM, Key Stretching & Post-Quantum

**Video Link:** [▶️ Watch Video #015 on YouTube](https://www.youtube.com/watch?v=u61J0xR_XPU&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=15)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 03 - Cryptography, PKI, Certificates & Key Exchange|Day 03: Cryptography, PKI, Certificates & Key Exchange]]  
**CompTIA Objective:** **1.4 Explain the importance of using appropriate cryptographic solutions (Encryption Technologies).**

---

## 💻 Hardware Cryptographic Processors: TPM vs. HSM

Hardware-based cryptography anchors digital security into physical silicon, preventing software-based malware, kernel rootkits, and hypervisor exploits from extracting raw encryption keys.

```
┌───────────────────────────────────────┬───────────────────────────────────────┐
│     TRUSTED PLATFORM MODULE (TPM)     │    HARDWARE SECURITY MODULE (HSM)     │
├───────────────────────────────────────┼───────────────────────────────────────┤
│ • Dedicated crypto chip soldered      │ • High-performance dedicated appliance│
│   onto motherboard (endpoint/laptop)  │   or PCIe card (datacenter/cloud)     │
│ • Single-device focus (BitLocker FDE) │ • Multi-server/enterprise focus       │
│ • Secure Boot platform measurement    │ • High-volume cryptographic operations│
│ • Stores Endorsement Key (EK) & SRK   │ • Tamper-resistant, self-zeroing     │
│ • Low cryptographic throughput        │ • High throughput (10,000+ ops/sec)   │
└───────────────────────────────────────┴───────────────────────────────────────┘
```

### 1. Trusted Platform Module (TPM - ISO/IEC 11889)
- **Physical Form:** A dedicated cryptographic microchip hardwired onto computer motherboards (standard in modern PCs, required for Windows 11).
- **Core Capabilities:**
  - **Hardware Root of Trust:** Stores cryptographic keys, digital certificates, and platform measurements.
  - **Endorsement Key (EK):** A unique private key burned permanently into silicon at the factory; cannot be modified or exported.
  - **Storage Root Key (SRK):** Protects keys created by the operating system (e.g., BitLocker volume encryption master key).
  - **Platform Configuration Registers (PCRs):** Records cryptographic hashes of firmware, BIOS/UEFI, and bootloader components during **Secure Boot** to detect kernel rootkits before the OS initializes.

### 2. Hardware Security Module (HSM)
- **Physical Form:** A hardened, tamper-evident physical appliance installed in datacenter server racks or as high-speed PCIe expansion cards (also available as Cloud HSM via AWS/Azure).
- **Core Capabilities:**
  - Dedicated to **centralized enterprise key management**: generating, storing, offloading, and revoking massive volumes of cryptographic keys.
  - Acts as the secure cryptographic vault for **Root CA private keys**, payment card processing (PCI-DSS PIN verification), and high-throughput SSL/TLS offloading.
  - **Physical Tamper Resistance:** Equipped with physical sensors that automatically zeroize (erase) all keys if physical drilling, thermal changes, or casing tampering is detected.

---

## 🔒 Key Stretching, Salting & Peppering

Passwords created by humans are inherently low-entropy. Attackers use GPU clusters and ASIC rigs to compute billions of hashes per second. **Key stretching** and **salting** neutralize these attacks:

```
                    ┌───────────────────────────────┐
                    │       User Password: "p@ss"   │
                    └───────────────┬───────────────┘
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │   SALT: Unique random string per user (e.g. "x9#F2!")  │
       │   • Eliminates Rainbow Table attacks                   │
       │   • Ensures identical passwords yield different hashes │
       └────────────────────────────┬───────────────────────────┘
                                    │
                                    ▼
       ┌────────────────────────────────────────────────────────┐
       │   KEY STRETCHING (Iterative Loop: 100,000+ Rounds)     │
       │   • PBKDF2 / bcrypt / scrypt / Argon2                  │
       │   • Forces GPU brute-force cracking to a dead crawl    │
       └────────────────────────────┬───────────────────────────┘
                                    │
                                    ▼
                      [ Stored Password Hash ]
```

### 1. Cryptographic Salting
- A sequence of random bits added to each password before hashing.
- **Why it matters:** If two users choose `"Winter2026!"`, their stored hashes will look completely different because their salts are unique. This completely defeats **precomputed Rainbow Tables**.

### 2. Password Pepper
- A secret constant value added to passwords before hashing, stored **separately from the database** (e.g., in a secure HSM or environment variable). If the database is exfiltrated via SQL injection, the attacker cannot crack the hashes without the pepper.

### 3. Key Stretching Algorithms
- **PBKDF2 (Password-Based Key Derivation Function 2):** Applies a pseudorandom function (like HMAC-SHA256) repeatedly over thousands of iterations.
- **bcrypt:** Based on the Blowfish cipher; incorporates adaptive work factors (iteration counts) that scale over time.
- **scrypt:** Specifically designed to require massive amounts of physical memory (RAM), rendering GPU and ASIC hardware mining rigs ineffective.
- **Argon2:** Winner of the Password Hashing Competition; recognized as the modern gold-standard password stretching algorithm with built-in memory-hard and side-channel resistance.

---

## ⚛️ Post-Quantum Cryptography (PQC)

Quantum computers leverage quantum mechanical phenomena (superposition and entanglement) to solve specific mathematical problems exponentially faster than classical supercomputers:

```
┌───────────────────────────────────────┬───────────────────────────────────────┐
│     QUANTUM COMPUTING THREAT          │          IMPACT ON CRYPTOGRAPHY       │
├───────────────────────────────────────┼───────────────────────────────────────┤
│ **Shor's Algorithm**                  │ ❌ **COMPLETELY BREAKS:**             │
│ Solves prime factorization & discrete │ • RSA (2048, 4096-bit)                │
│ logarithms in polynomial time.        │ • Diffie-Hellman / DHE                │
│                                       │ • Elliptic Curve Cryptography (ECC)   │
├───────────────────────────────────────┼───────────────────────────────────────┤
│ **Grover's Algorithm**                │ ⚠️ **WEAKENS BY HALF:**               │
│ Speeds up unstructured database search│ • Cuts effective key length in half:  │
│ and brute-force key cracking.         │   AES-128 behaves like AES-64 (Weak)  │
│                                       │   AES-256 behaves like AES-128 (SAFE!)│
│                                       │   SHA-256 behaves like SHA-128        │
└───────────────────────────────────────┴───────────────────────────────────────┘
```

### The NIST Post-Quantum Standards
To preempt the "Harvest Now, Decrypt Later" threat (where adversaries intercept and store encrypted traffic today waiting for quantum machines), NIST finalized initial PQC standards based on **Lattice-Based Cryptography**:
- **ML-KEM (formerly CRYSTALS-Kyber):** Primary standard for quantum-resistant General Encryption and Key Encapsulation.
- **ML-DSA (formerly CRYSTALS-Dilithium):** Primary standard for quantum-resistant Digital Signatures.
- **SLH-DSA (formerly SPHINCS+):** Stateless hash-based digital signature backup standard.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *Where are BitLocker encryption keys stored on a laptop?* Inside the **TPM (Trusted Platform Module)** chip.
2. *What does a TPM PCR register do?* Measures and records the cryptographic hash of the boot process to ensure system integrity (**Secure Boot**).
3. *What is the difference between TPM and HSM?* **TPM** is an onboard microchip for single endpoint device security; **HSM** is an enterprise-grade high-volume appliance for datacenters and CAs.
4. *Which quantum algorithm threatens RSA and ECC?* **Shor's algorithm**.
5. *Why is AES-256 considered quantum-resistant against Grover's algorithm?* Grover's algorithm reduces effective key length by half; AES-256 retains 128 bits of security, which is cryptographically unbreakable.
