# Video 006: Gap Analysis – Baselines, Benchmarking & Frameworks

**Video Link:** [▶️ Watch Video #006 on YouTube](https://www.youtube.com/watch?v=cuTVyyS5C7M&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=6)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 01 - Security Controls, CIA Triad & Zero Trust|Day 01: Security Controls, CIA Triad & Zero Trust]]  
**CompTIA Objective:** **1.2 Explain fundamental security concepts (Gap Analysis, Baselines, and Frameworks).**

---

## 🔍 What is a Gap Analysis?
A **Gap Analysis** is a structured, formal assessment methodology in which an organization compares its **Current State** (its existing security controls, technical architectures, operational practices, and policies) against a **Desired Future State** (a target benchmark, industry standard, security baseline, or regulatory framework).

```
   ┌────────────────────────────────────────────────────────┐
   │                     GAP ANALYSIS                       │
   └────────────────────────────────────────────────────────┘
          │                                      │
   [ CURRENT STATE ]                     [ DESIRED FUTURE STATE ]
Existing Controls & Posture              Target Standard / Framework
          │                                      │
          └──────────────────┬───────────────────┘
                             │
                             ▼
                    [ THE "GAP" IDENTIFIED ]
                • Missing Technical Controls
                • Policy Deficiencies
                • Outdated Infrastructure
                • Unpatched Vulnerabilities
                             │
                             ▼
              [ REMEDIATION ACTION PLAN / ROADMAP ]
            • Budget Allocation
            • Technology Procurement
            • Policy Revision & Training
```

- **The "Gap":** The difference between what you are currently doing and what you *should* or *must* be doing.
- **The Output:** A prioritized, costed **Remediation Action Plan (Roadmap)** detailing technical implementations, policy revisions, resource allocations, and timelines to close each identified shortfall.

---

## 🏛️ Benchmark Frameworks & Standards Used in Gap Analysis

To conduct an objective gap analysis, an organization must evaluate its posture against an authoritative, recognized benchmark:

| Benchmark / Framework | Origin / Scope | Why It Is Selected |
| :--- | :--- | :--- |
| **NIST Cybersecurity Framework (CSF 2.0)** | US National Institute of Standards & Technology | Universal framework organized into six core functions: **Govern, Identify, Protect, Detect, Respond, Recover**. Adaptable to any organization size. |
| **CIS Critical Security Controls (CIS Controls v8)** | Center for Internet Security | Highly prescriptive, prioritized list of **18 actionable technical safeguards** grouped into Implementation Groups (IG1, IG2, IG3) based on organizational resource maturity. |
| **ISO/IEC 27001 & 27002** | International Organization for Standardization | Global gold standard for establishing, certifying, and maintaining an **Information Security Management System (ISMS)**. |
| **NIST SP 800-53** | US Federal / Civilian Agencies | Massive catalog of over 1,000 security and privacy controls required for US federal systems and FedRAMP cloud authorizations. |
| **PCI DSS (Payment Card Industry)** | PCI Security Standards Council | Prescriptive requirements strictly mandatory for any organization processing, storing, or transmitting credit cardholder data. |

---

## 🪜 The 6-Step Gap Analysis Process

Professor Messer highlights the structured lifecycle of conducting an enterprise gap analysis:

```
Step 1: Define Scope & Framework
   └── Choose benchmark (e.g., CIS Controls IG1) and system boundaries.
Step 2: Assess Current State (Baseline Assessment)
   └── Audit configurations, scan assets, review written policies, interview staff.
Step 3: Analyze & Document the Gaps
   └── Compare current controls vs. framework requirements; record deficiencies.
Step 4: Perform Risk Assessment on Identified Gaps
   └── Calculate Likelihood x Impact; prioritize critical vulnerabilities.
Step 5: Formulate Remediation Action Plan (Roadmap)
   └── Assign milestone dates, budget, technical tools, and accountable project leads.
Step 6: Execute, Monitor & Validate
   └── Implement fixes, re-scan systems, and conduct follow-up audits.
```

### Deep Dive into Key Phases:
1. **Define Scope:** Avoid trying to analyze the entire enterprise at once if resources are constrained. Define boundaries (e.g., "The e-commerce customer web application and associated database backend").
2. **Current State Assessment:** Gather hard empirical evidence:
   - Vulnerability scan reports (Nessus, Qualys).
   - Firewall rulebase exports.
   - Active Directory Group Policy Objects (GPO).
   - Incident response procedures and employee training completion rates.
3. **Identify Gaps:** Look for both **technical gaps** (e.g., missing multi-factor authentication on administrative SSH sessions) and **administrative gaps** (e.g., security policies have not been reviewed in 3 years).
4. **Prioritization:** Not all gaps carry equal risk. A missing patch on an external internet-facing firewall carries urgent priority; a minor formatting error in an internal documentation wiki is low priority.

---

## ⚖️ Exam Nuance: Gap Analysis vs Risk Assessment vs Vulnerability Assessment

CompTIA frequently tests your ability to distinguish between these three closely related security evaluations:

| Evaluation Type | Core Question Answered | Primary Focus / Methodology |
| :--- | :--- | :--- |
| **Vulnerability Assessment** | *"What technical software or configuration flaws exist on my assets right now?"* | Automated, tool-driven scanning of IP addresses and hosts to detect CVEs, missing patches, open ports, and weak ciphers. |
| **Risk Assessment** | *"What threats could exploit our weaknesses, how likely is it, and what would the financial/operational damage be?"* | Evaluates Threat Sources × Vulnerabilities × Asset Values to calculate quantitative (ALE, SLE) or qualitative (High, Medium, Low) risk levels. |
| **Gap Analysis** | *"Where does our entire security program stand compared to an established regulatory or industry standard?"* | Compares current administrative, physical, and technical controls against an authoritative framework (NIST, CIS, ISO) to identify shortfalls and guide compliance investments. |

---

## 📌 Self-Check Review Questions
1. What are the two core states compared during a security gap analysis?
2. Which industry framework provides a prioritized list of 18 actionable defensive controls divided into three Implementation Groups (IG1, IG2, IG3)?
3. How does a Gap Analysis differ fundamentally from a Vulnerability Assessment?
4. What is the primary output of a completed gap analysis?

