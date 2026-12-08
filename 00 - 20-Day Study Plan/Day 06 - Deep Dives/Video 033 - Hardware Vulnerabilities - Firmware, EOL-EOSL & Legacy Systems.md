# Video 033: Hardware Vulnerabilities – Firmware, EOL/EOSL & Legacy Systems

**Video Link:** [▶️ Watch Video #033 on YouTube](https://www.youtube.com/watch?v=TaTaEvqjjDM&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=33)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 06 - Web Application Attacks (OWASP Top 10)|Day 06: Web Application Attacks (OWASP Top 10)]]  
**CompTIA Objective:** **2.3 Explain various types of vulnerabilities (Hardware — Firmware, End-of-Life & Legacy).**

---

## 🔧 What Are Hardware Vulnerabilities?

**Hardware Vulnerabilities** are physical, silicon, or low-level **firmware** flaws residing beneath the operating system. Because they operate below OS kernels and antivirus agents, hardware exploits are exceptionally difficult to detect, often survive full OS reinstalls, and sometimes **cannot be fully fixed without physically replacing the device**.

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                     HARDWARE VULNERABILITY LANDSCAPE                         │
├─────────────────────────┬──────────────────────────┬─────────────────────────┤
│   1. FIRMWARE FLAWS     │   2. SILICON / CPU BUGS  │  3. EOL / LEGACY HW     │
├─────────────────────────┼──────────────────────────┼─────────────────────────┤
│ • UEFI / BIOS bootkits  │ • Speculative execution  │ • End-of-Life (EOL)     │
│ • Router / switch ROMs  │   (Spectre & Meltdown)   │ • End-of-Service-Life   │
│ • BMC / iDRAC / iLO     │ • Rowhammer (DRAM bit    │   (EOSL) devices        │
│ • Embedded IoT / ICS    │   flips via electrical   │ • Unpatchable medical   │
│   controllers           │   interference)          │   & SCADA/OT hardware   │
└─────────────────────────┴──────────────────────────┴─────────────────────────┘
```

---

## 🧬 Core Hardware Vulnerability Categories (SY0-701)

### 1. Firmware Vulnerabilities (UEFI, BIOS, IoT & Peripherals)
- **Firmware** is low-level software stored in non-volatile memory (flash ROM/EEPROM) on motherboards, NICs, SSDs, printers, routers, and embedded IoT sensors.
- **Why Firmware Attacks Are Devastating:**
  - **Persistence:** A **UEFI Bootkit** (e.g., BlackLotus, LoJax) flashes itself into motherboard SPI flash memory. Even if an incident responder wipes the hard drive and reinstalls Windows cleanly, the malware reloads at boot!
  - **Infrequent Patching:** Organizations routinely patch OSes monthly yet ignore BIOS, switch firmware, RAID controller, and out-of-band management (iLO/iDRAC/IPMI) updates for years.
- **Defenses:** Enable **UEFI Secure Boot**, **TPM measured boot**, BIOS/UEFI password protection, and include firmware in routine vulnerability scanning & patch cycles.

### 2. End-of-Life (EOL) vs. End-of-Service-Life (EOSL)
CompTIA SY0-701 explicitly tests the lifecycle distinction:
- **End-of-Life (EOL):** The manufacturer stops **selling, marketing, or producing** the hardware/software product (though limited security patches or support contracts may still exist temporarily).
- **End-of-Service-Life (EOSL) / End-of-Support (EOS):** The manufacturer ceases **all technical support, firmware updates, and security patches**. Any newly discovered vulnerability remains open **forever**.

### 3. Legacy Systems (OT, ICS, SCADA & Medical Devices)
- Many critical industries run 15–25-year-old hardware (MRI scanners, factory PLCs, HVAC controllers, ATM controllers) that cost millions to replace and cannot run modern EDR or receive patches.
- **Compensating Controls (Exam Favorite):**
  - **Network Segmentation / Isolated VLANs** with strict firewall ACLs blocking internet access.
  - **Air-Gapping** for critical industrial control networks.
  - **Virtual Patching (IPS)** inspecting traffic entering/leaving the legacy segment.
  - **Hardware Wrappers / Reverse Proxies** handling modern TLS 1.3 termination in front of legacy HTTP/TLS 1.0 gear.

### 4. Silicon & Side-Channel Flaws (Context)
- **Speculative Execution Flaws (Spectre / Meltdown):** Exploit CPU branch-prediction optimizations to leak sensitive kernel or cross-process RAM via cache timing side channels.
- **Rowhammer:** Rapidly accesses adjacent DRAM memory rows to induce electrical charge leakage, flipping bits in neighboring protected memory cells to escalate privileges.
- **Physical Debug Interfaces (JTAG / UART):** Exposed circuit-board pins allowing attackers with physical access to dump raw firmware or extract hardcoded encryption keys.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *Why can a UEFI/BIOS firmware rootkit survive a full hard drive wipe and OS reinstall?* Because it resides inside **non-volatile motherboard flash memory**, outside the hard drive.
2. *What hardware control cryptographically verifies boot firmware and OS loaders before startup?* **UEFI Secure Boot** (backed by a **TPM**).
3. *What is the difference between EOL and EOSL?* **EOL (End-of-Life)** means the vendor stops selling the product; **EOSL (End-of-Service-Life)** means the vendor stops all security patches and support.
4. *How should an enterprise secure a mission-critical legacy hardware device that is EOSL and cannot be replaced?* Deploy **compensating controls** such as strict **VLAN isolation**, **air-gapping**, and **IPS virtual patching**.
5. *What is a side-channel CPU vulnerability like Spectre or Meltdown?* Exploits **CPU speculative execution** to leak protected memory across isolation boundaries.
