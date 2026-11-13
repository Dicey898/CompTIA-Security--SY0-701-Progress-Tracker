# 🛡️ CompTIA Security+ (SY0-701) Study Vault & Anki System

[![CompTIA Security+](https://img.shields.io/badge/CompTIA-Security%2B%20SY0--701-red?style=flat-square&logo=comptia)](https://www.comptia.org/certifications/security)
[![Obsidian Vault](https://img.shields.io/badge/Obsidian-Ready%20Vault-7C3AED?style=flat-square&logo=obsidian)](https://obsidian.md/)
[![Anki Flashcards](https://img.shields.io/badge/Anki-180%2B%20Cards%20(TSV)-2B79C2?style=flat-square&logo=anki)](https://apps.ankiweb.net/)
[![Plan](https://img.shields.io/badge/Curriculum-20--Day%20Balanced%20Plan-10B981?style=flat-square)](#-20-day-balanced-study-plan)

A comprehensive, production-grade **Obsidian Study Vault** and **Anki Flashcard System** systematically mapped to **Professor Messer's SY0-701 CompTIA Security+ Training Course** (121 videos) and the official CompTIA examination blueprint.

---

## 🎯 What's Inside

```
                    ┌──────────────────────────────────────────────┐
                    │      CompTIA Security+ SY0-701 Exam          │
                    │   90 Questions • 90 Minutes • Passing: 750   │
                    └──────────────────────┬───────────────────────┘
                                           │
         ┌───────────────┬─────────────────┼─────────────────┬───────────────┐
         ▼               ▼                 ▼                 ▼               ▼
     Domain 1        Domain 2          Domain 3          Domain 4        Domain 5
    General Sec       Threats          Security          Security        Gov, Risk
     Concepts        & Attacks       Architecture       Operations      & Compliance
      [ 12% ]         [ 22% ]           [ 18% ]           [ 28% ]          [ 20% ]
```

### 1. 🗓️ Balanced 20-Day Study Plan
- **Optimized Workload:** Groups short syllabus sections into cohesive daily modules averaging **40–50 minutes of video** (~5 to 7 videos), deep-dive vault notes, and ~12–16 spaced repetition cards per day.
- **Direct YouTube Video URLs:** Every single video entry includes direct playlist URLs (`https://www.youtube.com/watch?v=<ID>&list=...&index=...`) ensuring continuous playlist progression without search-query redirects.
- **Complete 121-Video Checklist:** Itemized inventory of all 121 course videos (Videos 0.1 through 5.6) mapped directly to their assigned Day and Obsidian study notes.

### 2. 🗃️ Anki Flashcard Decks (`Anki Decks/`)
Pre-formatted, pristine **TSV (Tab-Separated Values)** files with HTML formatting and tags ready to import into Anki:
- **Master Deck (`CompTIA_Security_Plus_SY0-701_Master_Deck.tsv`):** 183 exam-focused cards tagged with both domain objectives (`SY0-701::Domain1`, `SY0-701::4.5`) and daily tags (`SY0-701::Day01` through `SY0-701::Day20`).
- **20 Daily Decks (`Anki Decks/Daily Decks/`):** Dedicated TSV files for each day of the 20-day curriculum.
- **5 Domain Decks:** Focused topical decks for Domains 1 through 5.
- **Master Drills:**
  - `Common_Ports_and_Protocols.tsv` (25 high-yield port cards)
  - `Acronyms_and_Definitions.tsv` (30 essential acronym cards)
  - `Exam_Formulas_and_Calculations.tsv` (SLE, ARO, ALE, MTBF, MTTR)

### 3. 📚 Deep-Dive Conceptual Notes
- **31 Sub-Objective Notes:** Complete coverage across Domains 1 to 5 with comparison tables, attack scenarios, and mitigation strategies.
- **Master Reference & Cheat Sheets:**
  - Common Ports & Protocols Master Reference
  - Acronym Master List
  - Exam Formulas & Calculations Cheat Sheet
  - Performance-Based Questions (PBQ) Strategy Guide

---

## 📂 Vault Structure

```text
├── 00 - Security+ SY0-701 Dashboard.md                  # Main interactive root dashboard
├── 00 - 20-Day Study Plan/
│   ├── 00 - 20-Day Master Schedule.md                   # Complete 20-day roadmap
│   ├── Professor Messer SY0-701 Complete 121-Video Checklist.md # Itemized 121-video checklist
│   └── Day 01 - ... to Day 20 - ...                     # Daily study modules with direct links
├── 01 - Domain 1 - General Security Concepts/           # Objectives 1.1 to 1.4
├── 02 - Domain 2 - Threats Vulnerabilities and Mitigations/ # Objectives 2.1 to 2.5
├── 03 - Domain 3 - Security Architecture/               # Objectives 3.1 to 3.4
├── 04 - Domain 4 - Security Operations/                 # Objectives 4.1 to 4.9
├── 05 - Domain 5 - Security Program Management and Oversight/ # Objectives 5.1 to 5.5
├── 06 - Reference and Cheat Sheets/                     # Ports, Acronyms, Formulas, PBQ Guide
├── Anki Decks/
│   ├── CompTIA_Security_Plus_SY0-701_Master_Deck.tsv    # 183 Master cards
│   ├── Daily Decks/                                     # 20 Individual daily TSV files
│   ├── Domain_1_... to Domain_5_...tsv
│   ├── Common_Ports_and_Protocols.tsv
│   ├── Acronyms_and_Definitions.tsv
│   ├── Exam_Formulas_and_Calculations.tsv
│   └── README - Anki Import Guide.md                    # Detailed import instructions
└── scripts/                                             # Automated vault & TSV build pipeline
    ├── build_all.py                                     # Master build script
    ├── build_20_days.py                                 # 20-day plan & daily TSV generator
    └── direct_playlist_videos.json                      # 121-video database with IDs & titles
```

---

## 🚀 Getting Started

### Option A: Using with Obsidian
1. Download or clone this repository:
   ```bash
   git clone https://github.com/<YOUR-USERNAME>/<REPO-NAME>.git
   ```
2. Open **Obsidian**.
3. Click **Open folder as vault** and select the cloned folder.
4. Click on `00 - Security+ SY0-701 Dashboard.md` or `00 - 20-Day Study Plan/00 - 20-Day Master Schedule.md` to begin.

### Option B: Importing Flashcards into Anki
1. Open **Anki** desktop.
2. Go to **File** ➔ **Import...** (or press `Ctrl + I`).
3. Select any `.tsv` file from `Anki Decks/` or `Anki Decks/Daily Decks/`.
4. Ensure:
   - **Type:** `Basic`
   - **Field separator:** `Tab`
   - **Allow HTML in fields:** **Checked** (ensures bolding and clean line breaks render properly)
   - Field 1 ➔ **Front**, Field 2 ➔ **Back**, Field 3 ➔ **Tags**
5. Click **Import**. Full details are in `Anki Decks/README - Anki Import Guide.md`.

---

## ⚙️ Rebuilding / Modifying Notes & Decks
All notes, flashcards, and TSVs can be regenerated or customized programmatically:
```bash
python scripts/build_all.py
```

---

## 📜 Attributions & Disclaimer
- **Professor James Messer:** Course materials are mapped to [Professor Messer's free CompTIA SY0-701 Security+ Training Course](https://www.youtube.com/playlist?list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv). All video rights belong to Professor Messer.
- **CompTIA®:** CompTIA® and Security+® are registered trademarks of the Computing Technology Industry Association. This repository is an independent study aid and is not officially affiliated with or endorsed by CompTIA.
- **Content:** These materials are original study syntheses and conceptual notes designed for education and active recall under fair use. No braindumps or proprietary exam questions are included.

