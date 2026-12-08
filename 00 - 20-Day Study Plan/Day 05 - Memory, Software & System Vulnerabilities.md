# Day 05: Memory, Software & System Vulnerabilities

**Navigation:** [[Day 04 - Threat Actors, Vectors & Social Engineering|◀ Previous Day]] | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | [[Day 06 - Web Application Attacks (OWASP Top 10)|Next Day ▶]]  
**Exam Alignment:** Domain 2: Threats, Vulnerabilities & Mitigations • CompTIA Objective: **2.3 Explain various types of vulnerabilities (Memory, Software, Malicious Updates & Operating Systems)**

---

## 🎯 Day 05 Goals & Overview
Welcome to Day 05 of your CompTIA Security+ (SY0-701) journey! Today dives beneath the application layer into **low-level memory, concurrency, software update pipelines, and core operating system vulnerabilities**. You will master how attackers inject code into live RAM (DLL Injection, Reflective DLLs, Process Hollowing), overflow stack/heap/integer boundaries, exploit microsecond TOCTOU race conditions, weaponize trusted software update channels, and abuse Ring 0 kernel flaws and zero-day vulnerabilities—plus every OS and compiler defense (ASLR, DEP, Stack Canaries, Atomic Operations, Code Signing, Virtual Patching) tested on the exam.

- [x] Watch today's assigned Professor Messer YouTube modules (Videos #026 through #030).
- [x] Review each video's dedicated deep-dive study note in `Day 05 - Deep Dives/`.
- [x] Read and annotate the core Domain 2 vault note:
  - [[02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.3 - Vulnerability Types & Exposures|2.3 Vulnerability Types & Exposures]]
- [x] Import and drill today's expanded Anki flashcard deck: `Anki Decks/Daily Decks/Day05_Memory_Software__System_Vulnerabilities.tsv` (50 cards).
- [x] Complete the self-check recall challenge at the bottom of this note.

---

## 📺 Professor Messer Video Modules & Detailed Study Notes

Each video below links directly to its **YouTube stream** (preserving course playlist order) and its corresponding **in-depth study note**:

| Video # | Title & Topic | Watch Video | In-Depth Module Note | Core Focus |
| :---: | :--- | :---: | :--- | :--- |
| **026** | **Memory Injections (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=kBcTczu8FsM&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=26) | [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 026 - Memory Injections - DLL Injection, Process Hollowing & Defenses\|Video 026 Study Guide]] | DLL Injection, Reflective DLL Injection (fileless), Process Hollowing, DLL Side-Loading, Use-After-Free, Null Pointer Dereference, EDR. |
| **027** | **Buffer Overflows (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=0-qeeI5jTqU&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=27) | [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 027 - Buffer Overflows - Stack, Heap, Integer Overflows & ASLR-DEP\|Video 027 Study Guide]] | Stack vs Heap overflows, Integer Overflow wraparound, Buffer Over-Read (Heartbleed), Bounds Checking, Stack Canaries, DEP/NX, ASLR. |
| **028** | **Race Conditions (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=MKptc1lPSw8&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=28) | [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 028 - Race Conditions - TOCTOU, TOC-TOU Exploits & Locking Defenses\|Video 028 Study Guide]] | Concurrency timing flaws, TOCTOU (Time-of-Check to Time-of-Use), Symlink swaps, Atomic Operations, Mutexes/Locks, File Descriptors, ACID. |
| **029** | **Malicious Updates (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=KbtUrdBy9Yo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=29) | [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 029 - Malicious Updates - Supply Chain Poisoning, Code Signing & Verification\|Video 029 Study Guide]] | Compromised vendor pipelines (SolarWinds/NotPetya) vs fake browser update lures, Code Signing, SHA-256 verification, Canary rollouts, SBOM. |
| **030** | **Operating System Vulnerabilities (2.3)** | [▶️ YouTube](https://www.youtube.com/watch?v=narir8qpGq8&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=30) | [[00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 030 - Operating System Vulnerabilities - Kernel Flaws, Zero-Days & Patch Management\|Video 030 Study Guide]] | Ring 0 vs Ring 3, Kernel/BYOVD flaws, Zero-Day vs N-Day, Window of Exposure, Virtual Patching (IPS/WAF), EOL systems, CIS Benchmarks. |

---

## 🧠 High-Yield Concept Synthesis

### 1. Memory Injection & Memory Safety Matrix

| Technique / Bug | How It Operates in RAM | Primary Defense |
| :--- | :--- | :--- |
| **DLL Injection** | Forces an active trusted process (`explorer.exe`, `svchost.exe`) to load a malicious `.dll` from disk via `LoadLibrary()`. | EDR API monitoring, Code Integrity (WDAC), Least Privilege. |
| **Reflective DLL Injection** | Maps a malicious DLL **directly in RAM** without touching disk or OS module lists (purely fileless). | EDR live memory scanning & behavioral analysis. |
| **Process Hollowing** | Launches a legitimate process **suspended**, carves out its original RAM image, swaps in malware, and resumes it. | EDR process-image integrity checks (comparing RAM vs signed disk binary). |
| **Use-After-Free (UAF)** | Program reuses a **dangling pointer** after heap memory was freed, letting attacker data hijack execution. | Memory-safe languages (Rust, Go, C#), heap hardening. |
| **Memory Leak / Null Deref** | Failing to free RAM (exhausts memory) or dereferencing `NULL` (crashes process) → **Availability (DoS)**. | Static analysis (SAST), memory sanitizers, proper pointer validation. |

---

### 2. Buffer Overflows & OS-Level Mitigations

```
Stack Overflow Exploit:
[ Oversized Input ] ──► Overflows Buffer ──► Overwrites Return Pointer (EIP/RIP) ──► Executes Shellcode

Defenses Blocking Each Step:
1. Bounds Checking / Memory-Safe Code ──► Stops oversized write at the source
2. Stack Canary (Stack Guard)         ──► Detects overwritten stack before return & kills process
3. DEP / NX Bit                       ──► Marks stack & heap Non-Executable (blocks shellcode execution)
4. ASLR                               ──► Randomizes RAM addresses so hardcoded jumps fail
```

- **Integer Overflow:** Arithmetic result exceeds fixed bit width (e.g., `255 + 1 = 0`), wrapping around to bypass allocation size checks.
- **Buffer Over-Read (Heartbleed):** Reads past buffer bounds without crashing, leaking adjacent RAM secrets (keys, tokens).

---

### 3. Race Conditions & TOCTOU (Time-of-Check to Time-of-Use)

```
t=1 [ Privileged App ] Checks /tmp/file -> Safe!
t=2 [ Attacker ]       Swaps /tmp/file -> Symlink to /etc/passwd   ◄── EXPLOIT WINDOW
t=3 [ Privileged App ] Writes to /tmp/file -> CORRUPTS /etc/passwd!
```

- **Atomic Operations:** Combine check + use into one indivisible step so no thread can interleave.
- **Mutexes / Semaphores & ACID Transactions:** Enforce exclusive locks on shared memory or database rows.
- **File Descriptors:** Validate the open file handle (`fstat(fd)`) rather than re-checking the filename path.

---

### 4. Malicious Updates & Operating System Vulnerabilities

- **Malicious Updates:**
  - *Supply Chain Poisoning:* Vendor build server compromised before signing (e.g., SolarWinds SUNBURST)—binary carries a **real vendor signature**, requiring **staged/canary rollouts**, **EDR telemetry**, and **egress filtering**.
  - *Fake / Tampered Updates:* Counterfeit browser pop-ups or HTTP MitM injection—defeated by **HTTPS/TLS 1.3**, **Code Signing**, **SHA-256 checksums**, and **removing local admin rights**.
- **Operating System Privilege Rings:**
  - **Ring 0 (Kernel Mode):** Unrestricted hardware/RAM access (targeted by kernel exploits and **BYOVD** — Bring Your Own Vulnerable Driver).
  - **Ring 3 (User Mode):** Standard restricted application space.
- **Zero-Day vs. N-Day:**
  - **Zero-Day:** Unknown to vendor, **no patch exists** → mitigate with **Virtual Patching (IPS/WAF)**, **EDR**, **network segmentation**, or disabling the vulnerable service.
  - **N-Day / EOL:** Patch exists (unapplied) or OS is retired (**End-of-Life**) → patch rapidly via WSUS/MDM or isolate EOL systems with compensating controls.

---

## 🗃️ Today's Anki Flashcard Deck
- **File:** `Anki Decks/Daily Decks/Day05_Memory_Software__System_Vulnerabilities.tsv`
- **Card Count:** 50 high-yield cards
- **Anki Tag Filter:** `tag:SY0-701::Day05`

### Sample Flashcards Preview:
1. *What are the four primary memory injection techniques tested in cybersecurity?*
2. *What is the difference between Data Execution Prevention (DEP) and Address Space Layout Randomization (ASLR)?*
3. *What is a Time-of-Check to Time-of-Use (TOCTOU) vulnerability?*
4. *How did the SolarWinds SUNBURST malicious update bypass basic code-signing checks?*
5. *What is a Bring Your Own Vulnerable Driver (BYOVD) attack?*
6. *What are four primary compensating defenses against an unpatched Zero-Day vulnerability?*

---

## 🧠 End-of-Day Knowledge Challenge
Before moving to Day 06, test your mastery on these exam-style scenarios:
1. *An EDR alert flags `svchost.exe` running from `C:\Windows\System32`, yet its in-memory executable image does not match the signed binary on disk and it was initially spawned in a suspended state. Which memory injection technique occurred?*
2. *A C++ network daemon suffers a stack-based buffer overflow. Which OS defense ensures the CPU refuses to execute shellcode injected onto the stack, and which OS defense prevents the attacker from predicting the memory address of system libraries?*
3. *A financial web API allows an attacker to withdraw \$500 twice from a \$500 balance by sending two identical HTTP requests at the exact same millisecond. What vulnerability is this, and what backend fix eliminates it?*
4. *Why can a compromised vendor build pipeline defeat standard application allowlisting, and what operational practice reduces enterprise blast radius before deploying third-party patches?*
5. *A critical zero-day vulnerability is actively exploited in a public-facing OS service, and the vendor says a patch will take 7 days. Name three compensating controls you can deploy immediately.*
6. *An attacker loads a legitimately signed, outdated hardware utility `.sys` driver onto a Windows host to gain Ring 0 privileges and terminate the EDR agent. What is this technique called?*
