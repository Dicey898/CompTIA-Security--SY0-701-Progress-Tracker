# Day 08: Network, Wireless & Password Attacks & Mitigations

**Navigation:** [[Day 07 - Malware Types, LOLBins & Core Ports Drill|◀ Previous Day]] | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | [[Day 09 - Cloud Models, Virtualization & Containers|Next Day ▶]]
**Exam Alignment:** Domain 2: Threats, Vulnerabilities & Mitigations • CompTIA Objective: **2.4 Attacks & 2.5 Mitigations**

---

## 🎯 Day 08 Goals
- [ ] Watch today's assigned Professor Messer YouTube videos (13 videos).
- [ ] Read and internalize the linked deep-dive study notes below.
- [ ] Import and review today's Anki flashcard deck: `Anki Decks/Daily Decks/Day08_Network_Wireless__Password_Attacks__Mitigations.tsv` (10 cards).
- [ ] Answer the self-check recall questions at the bottom of this note.

---

## 📺 Professor Messer Video Modules for Today
▶️ **Course Playlist:** [Professor Messer CompTIA SY0-701 YouTube Playlist](https://www.youtube.com/playlist?list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv)

- [ ] **Video #044 – Physical Attacks - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=oIpOuTX2HRs&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=44)
- [ ] **Video #045 – Denial of Service - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=Z7OntvK--PQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=45)
- [ ] **Video #046 – DNS Attacks - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=BoxeL5ybOXI&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=46)
- [ ] **Video #047 – Wireless Attacks - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=tSLqrKhUvts&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=47)
- [ ] **Video #048 – On-path Attacks - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=M_Af6_8JTuo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=48)
- [ ] **Video #049 – Replay Attacks - CompTIA Security+ SY0-701- 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=ai6qS13gKRo&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=49)
- [ ] **Video #050 – Malicious Code - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=xDhUBQ_lnUA&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=50)
- [ ] **Video #051 – Application Attacks - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=yRSqIGjeb7s&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=51)
- [ ] **Video #052 – Cryptographic Attacks - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=7aJaEQy6Yoc&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=52)
- [ ] **Video #053 – Password Attacks - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=-ZfbifHwEVE&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=53)
- [ ] **Video #054 – Indicators of Compromise - CompTIA Security+ SY0-701 - 2.4** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=x72hG9GvkaQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=54)
- [ ] **Video #055 – Segmentation and Access Control - CompTIA Security+ SY0-701 - 2.5** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=yDeDGCh_PDs&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=55)
- [ ] **Video #056 – Mitigation Techniques - CompTIA Security+ SY0-701 - 2.5** — [▶️ Watch Video on YouTube](https://www.youtube.com/watch?v=Fc8ZJfmapbI&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=56)

---

## 📖 Core Study Material
Refer directly to the comprehensive study notes in your vault:
> [[02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.4 - Indicators of Malicious Activity (Malware, Social Eng, Network Attacks).md]]
> [[02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.5 - Enterprise Mitigation Techniques.md]]

---

## 🗃️ Today's Anki Flashcards
- **File:** `Anki Decks/Daily Decks/Day08_Network_Wireless__Password_Attacks__Mitigations.tsv`
- **Card Count:** 10 high-yield cards
- **Anki Tag Filter:** `tag:SY0-701::Day08`

### Flashcard Preview (Sample Questions):
1. **How does ARP Poisoning facilitate a Man-in-the-Middle (On-Path) attack on a local LAN?**
2. **What is an Evil Twin wireless attack?**
3. **What is the difference between Password Spraying and Credential Stuffing?**
4. **What is a Pass-the-Hash attack?**
5. **Why is Application Allowlisting superior to Application Blocklisting in high-security environments?**
6. **What is the difference between Bluejacking and Bluesnarfing?**

---

## 🧠 End-of-Day Quick Self-Check
1. *Can you explain today's core concepts without referring back to the notes?*
2. *Did you encounter any acronyms or ports today that need drilling? Check [[06 - Reference and Cheat Sheets/CompTIA Security+ SY0-701 Acronym Master List|Acronym Master List]].*
3. *Have you completed your Anki reviews for today?*
