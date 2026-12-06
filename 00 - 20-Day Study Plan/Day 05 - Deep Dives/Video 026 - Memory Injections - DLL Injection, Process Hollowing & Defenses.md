# Video 026: Memory Injections – DLL Injection, Process Hollowing & Defenses

**Video Link:** [▶️ Watch Video #026 on YouTube](https://www.youtube.com/watch?v=kBcTczu8FsM&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=26)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 05 - Memory, Software & System Vulnerabilities|Day 05: Memory, Software & System Vulnerabilities]]  
**CompTIA Objective:** **2.3 Explain various types of vulnerabilities (Application — Memory Injection).**

---

## 💉 What is Memory Injection?

**Memory Injection** (also called **Process Injection**) is an attack technique where an adversary forces malicious code into the **live virtual address space (RAM)** of another legitimate, trusted running process (such as `explorer.exe`, `svchost.exe`, or `chrome.exe`).

### Why Attackers Use Memory Injection:
1. **Defense Evasion (Stealth):** The malicious code executes *inside* a signed, trusted OS binary—hiding from Task Manager, process allowlists, and basic host firewall rules.
2. **Privilege Inheritance:** The injected payload automatically inherits the security context, memory access, and permissions of the host process.
3. **Fileless Execution:** Advanced memory injections (like Reflective DLL Injection) run purely in RAM without ever writing a malicious `.dll` or `.exe` to the hard disk, evading traditional signature-based antivirus.

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                        MEMORY INJECTION MECHANISM                            │
├──────────────────────────────────────────────────────────────────────────────┤
│  [ Malicious Loader ]                                                        │
│         │                                                                    │
│         │ 1. OpenProcess() ───────► Acquire handle to trusted process        │
│         │ 2. VirtualAllocEx() ────► Allocate RWX memory inside target RAM    │
│         │ 3. WriteProcessMemory() ► Copy shellcode / DLL path into memory    │
│         │ 4. CreateRemoteThread() ► Force target process to execute payload  │
│         ▼                                                                    │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │  LEGITIMATE RUNNING PROCESS (e.g., explorer.exe / svchost.exe)         │  │
│  │  [ Normal Signed Code ]   [ Normal Heap ]   [ INJECTED MALICIOUS CODE ]│  │
│  └────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## 🧬 Primary Memory Injection Techniques

| Technique | How It Works | Key Security Indicator / Exam Clue |
| :--- | :--- | :--- |
| **DLL Injection** | Forces a running Windows process to load a malicious Dynamic Link Library (`.dll`) from disk via `LoadLibrary()`. | Suspicious unsigned `.dll` loaded inside a signed system process (`svchost.exe`). |
| **Reflective DLL Injection** | Maps a malicious DLL **directly from memory** without touching the disk or calling Windows `LoadLibrary()`. | Purely **fileless**; never appears in the OS loaded-modules list; requires EDR memory scanning to detect. |
| **Process Hollowing** | Launches a legitimate process in a **suspended state**, unmaps ("hollows out") its legitimate code in RAM, replaces it with malware, and resumes execution. | Process name, path, and parent look legitimate, yet its in-memory image mismatches the signed binary on disk! |
| **DLL Side-Loading / Hijacking** | Places a malicious DLL with the same name as a required library earlier in the **Windows DLL search order** so a signed app loads it automatically. | Legitimate signed `.exe` placed in a writable folder alongside an unsigned malicious `.dll`. |
| **Thread Execution Hijacking** | Suspends an existing thread inside a target process, redirects its instruction pointer (EIP/RIP) to injected shellcode, and resumes the thread. | Avoids noisy `CreateRemoteThread()` API calls to evade simple EDR triggers. |

---

## 🔍 Memory Safety Bugs Enabling Injection: Use-After-Free & Null Pointer Dereference

Memory injection is frequently paired with memory corruption vulnerabilities in C/C++ applications:
- **Use-After-Free (UAF):** An application frees a chunk of heap memory but fails to clear the pointer (**dangling pointer**). If an attacker allocates malicious data into that freed slot before the app reuses the dangling pointer, the app executes the attacker's payload.
- **Null Pointer Dereference:** Software attempts to read or write memory through a pointer initialized to `NULL` (`0x00000000`), usually triggering an immediate crash (Denial of Service) or, in legacy kernels, local privilege escalation.
- **Memory Leak:** A program repeatedly allocates memory without releasing it, gradually exhausting available RAM and causing system instability or crash (Availability impact).

---

## 🛡️ Defending Against Memory Injection

1. **Endpoint Detection and Response (EDR):** Monitors sensitive Windows API sequences (`VirtualAllocEx`, `WriteProcessMemory`, `CreateRemoteThread`, `NtUnmapViewOfSection`) and inspects live RAM for unbacked executable memory regions.
2. **Principle of Least Privilege & Process Isolation:** Standard users cannot acquire `PROCESS_ALL_ACCESS` handles to elevated `SYSTEM` processes; Protected Process Light (PPL) prevents even local admins from injecting into critical processes like `lsass.exe`.
3. **Memory-Safe Languages:** Migrating critical parsers and components from C/C++ to memory-safe languages (**Rust, Go, C#, Java**) eliminates pointer manipulation bugs at compile/runtime.
4. **Application Allowlisting & Code Integrity (WDAC / HVCI):** Enforces cryptographic signature verification on all executables and DLLs before they can map into memory.
5. **Address Space Layout Randomization (ASLR) & Data Execution Prevention (DEP):** Makes predicting target memory addresses and executing injected data segments dramatically harder.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What is Memory Injection?* Inserting and executing malicious code inside the **live RAM address space of a legitimate running process**.
2. *What is DLL Injection?* Forcing an active process to load a malicious Dynamic Link Library so the malware runs under that process's identity and privileges.
3. *How does Process Hollowing differ from standard DLL Injection?* Process Hollowing spawns a legitimate process **suspended**, carves out its original code from RAM, swaps in malware, and resumes it.
4. *What is a Use-After-Free (UAF) vulnerability?* Continuing to reference a **dangling pointer** after its memory block has already been freed, allowing attackers to hijack execution.
5. *Which security tool is best suited to detect fileless Reflective DLL Injection?* **EDR (Endpoint Detection and Response)** performing behavioral API and live memory inspection.
