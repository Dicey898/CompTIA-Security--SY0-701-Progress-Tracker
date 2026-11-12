# Anki Import Guide for CompTIA Security+ SY0-701

This directory contains pristine **TSV (Tab-Separated Values)** files specifically prepared for importing into **Anki** (Desktop, Web, AnkiDroid, or AnkiMobile).

---

## Available Decks

| File Name | Topic / Scope | Card Count |
| :--- | :--- | :--- |
| `CompTIA_Security_Plus_SY0-701_Master_Deck.tsv` | Complete Full Exam Syllabus (All Domains + Ports + Acronyms + Formulas) | 120+ |
| `Domain_1_General_Security_Concepts.tsv` | Domain 1: Controls, Zero Trust, PKI, Cryptography | 24 |
| `Domain_2_Threats_Vulnerabilities_and_Mitigations.tsv` | Domain 2: Malware, Social Eng, Attacks, Vulnerabilities | 23 |
| `Domain_3_Security_Architecture.tsv` | Domain 3: Cloud, Network Design, Data Protection, Resilience | 17 |
| `Domain_4_Security_Operations.tsv` | Domain 4: Hardening, IAM, Forensics, IR, Personnel | 21 |
| `Domain_5_Security_Program_Management_and_Oversight.tsv` | Domain 5: Governance, Risk, Agreements, Compliance, SOC | 11 |
| `Common_Ports_and_Protocols.tsv` | Master Ports & Protocols Drill Deck | 25 |
| `Acronyms_and_Definitions.tsv` | High-Yield Security+ Acronyms | 30 |
| `Exam_Formulas_and_Calculations.tsv` | SLE, ARO, ALE, MTBF, MTTR Calculations | 6 |

---

## Step-by-Step Import Instructions (Anki Desktop)

1. Open **Anki**.
2. Click **File** ➔ **Import...** (or press `Ctrl + I`).
3. Navigate to this `Anki Decks/` folder inside your Obsidian vault:
   `D:\Vaults\CompTIA Security+ SY0-701\Anki Decks\`
4. Select the desired `.tsv` file (e.g., `CompTIA_Security_Plus_SY0-701_Master_Deck.tsv`).
5. In the Anki Import Dialog window:
   - **Type:** `Basic`
   - **Deck:** Choose or create a deck named `CompTIA Security+ SY0-701`
   - **Field separator:** Set to `Tab`
   - **Allow HTML in fields:** Ensure this box is **CHECKED** (Our cards use clean HTML tags `<b>` and `<br>` for beautiful multi-line formatting).
   - **Field mapping:**
     - Field 1 ➔ **Front**
     - Field 2 ➔ **Back**
     - Field 3 ➔ **Tags**
6. Click **Import**.

---

## Recommended Daily Review Strategy
- Set new cards per day to **15 - 20**.
- Complete all daily reviews without skipping.
- Tag filters in Anki can be used to study specific sub-objectives (e.g., `tag:SY0-701::4.5` for Identity & Access Management).
