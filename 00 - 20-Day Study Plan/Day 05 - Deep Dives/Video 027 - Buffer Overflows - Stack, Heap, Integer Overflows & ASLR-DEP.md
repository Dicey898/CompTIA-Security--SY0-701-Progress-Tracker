# Video 027: Buffer Overflows – Stack, Heap, Integer Overflows & ASLR/DEP

**Video Link:** [▶️ Watch Video #027 on YouTube](https://www.youtube.com/watch?v=0-qeeI5jTqU&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=27)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 05 - Memory, Software & System Vulnerabilities|Day 05: Memory, Software & System Vulnerabilities]]  
**CompTIA Objective:** **2.3 Explain various types of vulnerabilities (Application — Buffer Overflow & Integer Overflow).**

---

## 💥 What is a Buffer Overflow?

A **buffer** is a contiguous, fixed-size block of RAM allocated by a program to temporarily store data (such as a username or network packet). A **Buffer Overflow** occurs when an application writes **more data into a buffer than it was allocated to hold**, spilling excess bytes into adjacent memory locations.

### Consequences of a Buffer Overflow:
- **Availability Impact (Crash / DoS):** Overwriting adjacent data corrupts program state, triggering a segmentation fault (`SIGSEGV`) and crashing the service.
- **Confidentiality & Integrity Impact (Arbitrary Code Execution):** If the attacker carefully crafts the overflow payload to overwrite a **saved return address** on the stack, the CPU jumps directly to the attacker's **shellcode**, granting full Remote Code Execution (RCE) or Local Privilege Escalation.

```
Normal Execution (Buffer holds 8 bytes):
┌─────────────────────────┬─────────────────────────┬─────────────────────────┐
│   Buffer [8 bytes]      │   Saved Base Pointer    │  Saved Return Address   │
│   "A l i c e \0 _ _"    │   (EBP / RBP)           │  0x004012A0 (Normal)    │
└─────────────────────────┴─────────────────────────┴─────────────────────────┘

Stack Buffer Overflow (Attacker sends 24 bytes: Padding + Malicious Return Addr + Shellcode):
┌─────────────────────────┬─────────────────────────┬─────────────────────────┐
│   "A A A A A A A A"     │   "A A A A A A A A"     │  0x7FFF0050 (HIJACKED!) │──► Jumps to
└─────────────────────────┴─────────────────────────┴─────────────────────────┘    Shellcode!
```

---

## 🧱 Stack-Based vs. Heap-Based vs. Integer Overflows

| Overflow Type | Memory Region / Mechanism | How It Is Exploited | Exam Clues |
| :--- | :--- | :--- | :--- |
| **Stack-Based Buffer Overflow** | **The Stack** (LIFO region holding local variables and function return addresses). | Overwrites the saved **Return Pointer (EIP/RIP)** so when the function exits, execution jumps to attacker shellcode. | Most classic overflow; relies on unsafe C functions like `strcpy()`, `gets()`, `sprintf()`. |
| **Heap-Based Buffer Overflow** | **The Heap** (dynamically allocated RAM via `malloc()` / `new`). | Corrupts heap metadata, adjacent object pointers, or function pointers to hijack program control flow. | More complex to exploit reliably; common in web browsers and network daemons. |
| **Integer Overflow (Wraparound)** | **Numeric Variables** (fixed bit-width signed/unsigned integers). | Adding to a maximum integer value causes it to **wrap around** to `0` or a negative number (e.g., 8-bit unsigned `255 + 1 = 0`), bypassing size checks and triggering a tiny buffer allocation followed by a massive heap overflow! | Arithmetic wraparound bypassing bounds checks or financial/quantity logic. |
| **Buffer Over-Read** | Reading past the end of an allocated buffer without overwriting it. | Leaks sensitive adjacent RAM contents (private keys, session tokens, passwords) back to the attacker (e.g., **Heartbleed CVE-2014-0160**). | Confidentiality breach via out-of-bounds memory read (no crash required). |

---

## 🛡️ Mitigating Buffer Overflows: Code, Compiler & OS Defenses

CompTIA SY0-701 expects you to know both **developer-level** and **operating-system-level** overflow mitigations:

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                     MULTI-LAYERED OVERFLOW DEFENSES                          │
├───────────────────────┬──────────────────────────────────────────────────────┤
│ 1. Bounds Checking &  │ Validate input length BEFORE copying to buffers;     │
│    Safe Functions     │ replace strcpy()/gets() with strncpy()/fgets().      │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 2. Memory-Safe        │ Languages like Rust, Go, Java, Python, and C#        │
│    Languages          │ automatically enforce bounds checking at runtime.    │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 3. Stack Canaries     │ Compiler inserts a secret random value ("canary")    │
│    (Stack Guard)      │ right before the return address; if altered before   │
│                       │ function return, the OS immediately kills the app.   │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 4. DEP / NX Bit       │ Marks memory pages as Non-Executable (Data vs Code); │
│    (W^X Policy)       │ prevents CPU from executing shellcode on stack/heap. │
├───────────────────────┼──────────────────────────────────────────────────────┤
│ 5. ASLR               │ Randomizes memory base addresses of stack, heap, and │
│                       │ libraries on every reboot/launch so hardcoded jumps  │
│                       │ fail reliably.                                       │
└───────────────────────┴──────────────────────────────────────────────────────┘
```

> [!IMPORTANT]
> **Exam Favorite Pair — DEP vs. ASLR:**
> - **DEP (Data Execution Prevention) / NX (No-Execute) bit:** Stops the CPU from **executing code stored in data-only memory regions** (stack/heap).
> - **ASLR (Address Space Layout Randomization):** **Randomizes memory addresses** of system libraries, stack, and heap every time a process starts so attackers cannot predict where to jump.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What causes a Buffer Overflow?* Writing **more data into a fixed-size memory buffer than it was allocated to hold**, corrupting adjacent memory.
2. *What is an Integer Overflow?* An arithmetic result exceeds a variable's maximum bit size and **wraps around** to zero or a negative value, bypassing security checks.
3. *How does DEP (Data Execution Prevention) stop buffer overflow exploits?* Marks stack and heap memory pages as **non-executable**, blocking injected shellcode from running.
4. *How does ASLR (Address Space Layout Randomization) hinder exploits?* **Randomizes memory locations** of code, stack, and libraries so hardcoded return pointers fail.
5. *What is a Stack Canary?* A secret guard value placed before the saved return address that detects stack corruption and aborts the program before control is hijacked.
6. *What is the best developer-level fix for buffer overflows?* Strict **input validation / bounds checking** and using memory-safe functions or languages.
