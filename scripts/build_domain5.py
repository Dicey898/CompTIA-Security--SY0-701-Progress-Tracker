import os

def get_domain5_notes():
    notes = {}
    
    notes["05 - Domain 5 - Security Program Management and Oversight/5.0 - Domain 5 Overview.md"] = """# Domain 5: Security Program Management and Oversight (20% of Examination)

## Overview
Domain 5 accounts for **20% of the CompTIA Security+ SY0-701 exam** (approximately 18 questions).

This domain tests your understanding of enterprise governance, cybersecurity frameworks, qualitative and quantitative risk analysis, third-party vendor management, regulatory compliance, privacy protections, and audit/SOC reporting mechanisms.

---

## Exam Objectives in Domain 5
- [[5.1 - Governance, Policies, Standards & Frameworks|5.1 Summarize elements of effective security governance]]
- [[5.2 - Risk Management & Quantitative Formulas|5.2 Explain elements of the risk management process]]
- [[5.3 - Third-Party Risk Assessment & Agreements|5.3 Explain the processes associated with third-party risk assessment and management]]
- [[5.4 - Compliance, Regulations & Privacy|5.4 Summarize elements of effective security compliance]]
- [[5.5 - Security Audits & SOC Reporting|5.5 Explain types and purposes of audits and assessments]]

---

## High-Yield Concepts & Exam Tips
1. **Governance Hierarchy:**
   - **Policy:** High-level executive mandate (**Mandatory**).
   - **Standard:** Measurable technical benchmark or requirement (**Mandatory**).
   - **Procedure:** Detailed step-by-step recipe/SOP (**Mandatory**).
   - **Guideline:** Recommended best practice (**Discretionary / Optional**).
2. **Quantitative Risk Formulas (Guaranteed Math Questions):**
   - $$\\text{SLE} = \\text{Asset Value (AV)} \\times \\text{Exposure Factor (EF)}$$
   - $$\\text{ALE} = \\text{SLE} \\times \\text{Annualized Rate of Occurrence (ARO)}$$
3. **Four Risk Treatment Strategies:**
   - **Mitigate (Remediate):** Apply security controls to decrease risk.
   - **Transfer (Share):** Purchase cyber insurance or outsource liability.
   - **Accept:** Acknowledge and retain risk within organizational appetite.
   - **Avoid:** Eliminate the activity entirely to eliminate the risk.
4. **Third-Party Legal Agreements:**
   - **SLA:** Guarantees service performance and uptime (99.99%).
   - **ISA:** Details technical connection requirements between two corporate networks.
   - **MOU/MOA:** Formalizes mutual understanding and terms of partnership.
5. **SOC Reports (AICPA):**
   - **SOC 2 Type 1:** Evaluates security control design at a **single point in time**.
   - **SOC 2 Type 2:** Evaluates operational effectiveness of controls over **a period of time (e.g., 6-12 months)**.

---
## Related Flashcard Decks
- [[Anki Decks/Domain_5_Security_Program_Management_and_Oversight.tsv|Domain 5 Anki Flashcard TSV]]
- [[Anki Decks/Exam_Formulas_and_Calculations.tsv|Risk Formulas Anki Deck]]
- [[Anki Decks/CompTIA_Security_Plus_SY0-701_Master_Deck.tsv|Full SY0-701 Master Deck]]
"""

    notes["05 - Domain 5 - Security Program Management and Oversight/5.1 - Governance, Policies, Standards & Frameworks.md"] = """# 5.1 Governance, Policies, Standards & Frameworks

## 1. Security Governance Document Hierarchy

```
┌──────────────────────────────────────────────────┐
│                   POLICIES                       │
│ High-level corporate mandates issued by executive│
│ leadership. MANDATORY (e.g., AUP, Password Policy)│
└────────────────────────┬─────────────────────────┘
                         ▼
┌──────────────────────────────────────────────────┐
│                  STANDARDS                       │
│ Specific, measurable technical requirements and  │
│ baselines. MANDATORY (e.g., AES-256 for all SSDs)│
└────────────────────────┬─────────────────────────┘
                         ▼
┌──────────────────────────────────────────────────┐
│                 PROCEDURES                       │
│ Step-by-step procedural workflows (SOPs).        │
│ MANDATORY (e.g., Server Decommissioning Steps)   │
└────────────────────────┬─────────────────────────┘
                         ▼
┌──────────────────────────────────────────────────┐
│                 GUIDELINES                       │
│ Recommended best practices and practical advice. │
│ DISCRETIONARY / OPTIONAL (e.g., Passphrase Tips) │
└──────────────────────────────────────────────────┘
```

---

## 2. Industry Security Frameworks
- **NIST Cybersecurity Framework (CSF 2.0):**
  - Six Core Functions: **Govern (added in 2.0)**, **Identify**, **Protect**, **Detect**, **Respond**, **Recover**.
- **ISO/IEC 27001:** International standard establishing requirements for an **Information Security Management System (ISMS)**. Certified by external auditors.
- **ISO/IEC 27002:** Practical code of practice detailing implementation guidance for security controls specified in 27001.
- **CIS Critical Security Controls (CIS Controls):** Prioritized set of 18 prescriptive actions to defend enterprise systems against pervasive cyber threats.
"""

    notes["05 - Domain 5 - Security Program Management and Oversight/5.2 - Risk Management & Quantitative Formulas.md"] = """# 5.2 Risk Management & Quantitative Formulas

## 1. Risk Analysis Methodologies
- **Qualitative Risk Assessment:**
  - Subjective assessment using qualitative scales (High, Medium, Low; or 1-5 matrix) evaluating Likelihood vs. Impact.
  - Fast, visual, easily understood by business executives.
- **Quantitative Risk Assessment:**
  - Objective numeric and financial analysis calculating monetary impact of risks.

---

## 2. Quantitative Risk Formulas (Crucial for Exam PBQs)

### Key Variables:
- **Asset Value (AV):** Monetary worth of the asset (hardware, software, data, reputation).
- **Exposure Factor (EF):** Percentage of asset value lost during an incident (e.g., 25% damage = 0.25).
- **Single Loss Expectancy (SLE):** Monetary loss incurred each single time a specific risk event occurs.
  $$\\text{SLE} = \\text{AV} \\times \\text{EF}$$
- **Annualized Rate of Occurrence (ARO):** The estimated frequency of the incident occurring within a single calendar year (e.g., once every 2 years = 0.5; three times a year = 3.0).
- **Annualized Loss Expectancy (ALE):** Total expected annual financial loss from this risk.
  $$\\text{ALE} = \\text{SLE} \\times \\text{ARO} = (\\text{AV} \\times \\text{EF}) \\times \\text{ARO}$$

### Cost-Benefit Analysis of Countermeasures:
$$\\text{Annual Cost Benefit} = (\\text{ALE before Control} - \\text{ALE after Control}) - \\text{Annual Cost of Control}$$
*Rule:* If the annual cost of the control exceeds the reduction in ALE, the control is financially unjustifiable.

---

## 3. Four Risk Treatment Options
1. **Risk Mitigation (Remediation):** Implementing controls to reduce vulnerability or impact (e.g., installing firewalls or updating patches).
2. **Risk Transference (Sharing):** Transferring the financial or operational burden to a third party (e.g., purchasing cyber insurance policy or outsourcing server hosting).
3. **Risk Acceptance:** Choosing to tolerate the residual risk without adding controls because cost exceeds potential loss, retaining it within **risk appetite**.
4. **Risk Avoidance:** Discontinuing or eliminating the risky activity entirely (e.g., disabling a legacy insecure service or exiting an unstable overseas market).
"""

    notes["05 - Domain 5 - Security Program Management and Oversight/5.3 - Third-Party Risk Assessment & Agreements.md"] = """# 5.3 Third-Party Risk Assessment & Agreements

## 1. Third-Party Risk Assessment
- Performing vendor due diligence, supply chain risk evaluations, security questionnaire reviews (SIG, CAIQ).
- Establishing **Right-to-Audit** clauses granting authority to inspect vendor security controls and certifications.

---

## 2. Master Agreement Comparison Table

| Agreement Type | Full Name | Primary Purpose | Key Focus |
| :--- | :--- | :--- | :--- |
| **SLA** | Service Level Agreement | Legally binding contract defining specific service performance metrics. | Guarantees minimum uptime (e.g., 99.99%), maximum latency, and financial penalties for breach. |
| **MOU** | Memorandum of Understanding | High-level preliminary document signaling mutual commitment. | Non-binding; outlines shared goals before drafting formal legal contracts. |
| **MOA** | Memorandum of Agreement | Formal conditional document detailing mutual actions and commitments. | Legally binding predecessor or complement to full contract. |
| **ISA** | Interconnection Security Agreement | Technical document governing direct interconnection between two distinct networks. | Defines firewall requirements, encryption protocols, and technical boundaries between partner networks. |
| **NDA** | Non-Disclosure Agreement | Legal contract protecting confidential information from disclosure. | Protects proprietary source code, business trade secrets, and customer data. |
| **BPA** | Business Partners Agreement | Operational contract governing partnership between commercial entities. | Outlines profit sharing, liabilities, capital contributions, and dissolution terms. |
"""

    notes["05 - Domain 5 - Security Program Management and Oversight/5.4 - Compliance, Regulations & Privacy.md"] = """# 5.4 Compliance, Regulations & Privacy

## 1. Key Regulatory Frameworks
- **GDPR (General Data Protection Regulation):**
  - Comprehensive European Union privacy regulation protecting Personal Identifiable Information (PII) of EU citizens.
  - *Key Provisions:* Mandatory breach notification within **72 hours**, Right to Erasure ("Right to be Forgotten"), Right to Data Portability.
- **HIPAA (Health Insurance Portability and Accountability Act):**
  - US federal regulation safeguarding Protected Health Information (PHI).
  - Governs Covered Entities (hospitals, doctors) and Business Associates.
- **PCI DSS (Payment Card Industry Data Security Standard):**
  - Private industry contractual standard mandated by major credit card brands for any entity storing, processing, or transmitting Cardholder Data (CHD).
- **SOX (Sarbanes-Oxley Act):**
  - US law mandating internal accounting controls and IT data accuracy for publicly traded corporations to protect investors.

---

## 2. Privacy & Data Roles
- **Data Subject:** The individual person to whom personal data pertains (e.g., consumer, patient, user).
- **Data Controller:** The organization determining the purposes and means of processing personal data.
- **Data Processor:** The third-party entity processing personal data solely on behalf of the controller (e.g., cloud hosting provider, payroll processor).
- **Data Protection Officer (DPO):** Independent corporate officer tasked with monitoring regulatory compliance and serving as liaison to supervisory authorities.
"""

    notes["05 - Domain 5 - Security Program Management and Oversight/5.5 - Security Audits & SOC Reporting.md"] = """# 5.5 Security Audits & SOC Reporting

## 1. Security Audits & Assessments
- **Internal Audit:** Conducted by in-house auditors to verify internal adherence to corporate security policies and standard operating procedures.
- **External Audit:** Independent third-party CPA/security auditing firm validating compliance against regulatory standards (PCI DSS, ISO 27001).

---

## 2. AICPA SOC Reports

```
┌─────────────────────────────────────────────────────────────┐
│                 AICPA System & Organization Controls        │
├─────────┬───────────────────────────────────────────────────┤
│ Report  │ Focus Area                                        │
├─────────┼───────────────────────────────────────────────────┤
│ SOC 1   │ Internal Controls over Financial Reporting (ICFR) │
├─────────┼───────────────────────────────────────────────────┤
│ SOC 2   │ Trust Services Criteria: Security, Availability,  │
│         │ Confidentiality, Processing Integrity, Privacy   │
├─────────┼───────────────────────────────────────────────────┤
│ SOC 3   │ Publicly distributable summary of SOC 2 report   │
└─────────┴───────────────────────────────────────────────────┘
```

### Type 1 vs. Type 2 SOC Reports (Critical Exam Distinction):
- **Type 1 Report:**
  - Evaluates the **suitability of the design of controls** at a **single specific point in time** (e.g., as of December 31).
  - Answers: *Are the controls appropriately designed?*
- **Type 2 Report:**
  - Evaluates the **operating effectiveness of controls** over a **minimum duration of time (typically 6 to 12 months)**.
  - Answers: *Did the controls actually operate effectively throughout the past year?*
  - **Gold standard** for vendor risk evaluation.
"""

    return notes


def get_domain5_flashcards():
    cards = [
        # 5.1 Governance
        (
            "What is the difference between a Security Policy, a Standard, a Procedure, and a Guideline?",
            "<b>Policy:</b> High-level mandatory corporate directive issued by executive management.<br><b>Standard:</b> Mandatory specific technical rule or baseline (e.g., AES-256 for all laptops).<br><b>Procedure:</b> Mandatory step-by-step operational instruction (SOP).<br><b>Guideline:</b> Recommended, discretionary best practice.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.1 Governance"
        ),
        (
            "What are the six core functions of the NIST Cybersecurity Framework (CSF 2.0)?",
            "1. <b>Govern</b> (introduced in CSF 2.0)<br>2. <b>Identify</b><br>3. <b>Protect</b><br>4. <b>Detect</b><br>5. <b>Respond</b><br>6. <b>Recover</b>",
            "SY0-701 SY0-701::Domain5 SY0-701::5.1 Frameworks"
        ),
        (
            "What is the difference between ISO/IEC 27001 and ISO/IEC 27002?",
            "<b>ISO 27001:</b> Formally specifies the requirements for establishing, implementing, and maintaining an Information Security Management System (ISMS); organizations earn certification against it.<br><br><b>ISO 27002:</b> Provides practical guidance and code of practice on how to implement the security controls specified in 27001.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.1 Frameworks"
        ),
        # 5.2 Risk Management
        (
            "What is the formula for calculating Single Loss Expectancy (SLE)?",
            "<b>SLE = Asset Value (AV) × Exposure Factor (EF)</b><br><br><i>Example:</i> A $100,000 server that loses 40% of its value during a flood has an SLE of $40,000.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.2 RiskFormulas"
        ),
        (
            "What is the formula for calculating Annualized Loss Expectancy (ALE)?",
            "<b>ALE = SLE × ARO (Annualized Rate of Occurrence)</b><br><br><i>Example:</i> If an SLE is $40,000 and the flood occurs once every 5 years (ARO = 0.20), the ALE = $40,000 × 0.20 = $8,000/year.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.2 RiskFormulas"
        ),
        (
            "What are the four primary risk response / treatment strategies?",
            "1. <b>Mitigate:</b> Apply safeguards to reduce risk (e.g., install firewall).<br>2. <b>Transfer:</b> Shift risk to a third party (e.g., buy cyber insurance).<br>3. <b>Accept:</b> Retain the risk within acceptable risk appetite.<br>4. <b>Avoid:</b> Cease the risky activity entirely.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.2 RiskManagement"
        ),
        # 5.3 Third-Party Risk
        (
            "What is an Interconnection Security Agreement (ISA)?",
            "A technical agreement specifying the technical, security, and cryptographic requirements for establishing a direct network connection between two partner organizations.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.3 ThirdPartyRisk"
        ),
        (
            "What is the purpose of a Service Level Agreement (SLA)?",
            "A legally binding contract between service provider and customer explicitly defining performance metrics, service availability/uptime guarantees (e.g., 99.99%), and financial remedies for downtime.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.3 ThirdPartyRisk"
        ),
        # 5.4 Compliance & Privacy
        (
            "Under GDPR, within how many hours must a data breach be reported to supervisory authorities?",
            "Within <b>72 hours</b> of becoming aware of the breach.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.4 Compliance"
        ),
        (
            "Under privacy laws, what is the difference between a Data Controller and a Data Processor?",
            "<b>Data Controller:</b> Decides <i>why</i> and <i>how</i> personal data is collected and processed.<br><br><b>Data Processor:</b> A third party that processes data <i>strictly on behalf of and according to instructions from</i> the Data Controller.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.4 Privacy"
        ),
        # 5.5 Audits & SOC
        (
            "What is the critical difference between a SOC 2 Type 1 and a SOC 2 Type 2 report?",
            "<b>SOC 2 Type 1:</b> Tests the suitability of security control design at a <b>single snapshot in time</b>.<br><br><b>SOC 2 Type 2:</b> Tests the operating effectiveness of security controls over a <b>duration of time (typically 6-12 months)</b>.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.5 Audits"
        ),
        # Domain 5 Extra High-Yield Cards
        (
            "What is a Business Impact Analysis (BIA) and what are its key outputs?",
            "A systematic process identifying mission-essential functions (MEFs), critical assets, and assessing the financial and operational impact of disruptions.<br><br><b>Key Outputs:</b> Maximum Tolerable Downtime (MTD), Recovery Time Objective (RTO), and Recovery Point Objective (RPO).",
            "SY0-701 SY0-701::Domain5 SY0-701::5.2 BIA"
        ),
        (
            "What is a Data Processing Agreement (DPA)?",
            "A legally binding contract required under regulations like GDPR between a Data Controller and a Data Processor regulating the scope, purpose, and security safeguards of personal data processing.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.3 ThirdPartyRisk"
        ),
        (
            "What is the difference between a SOC 2 and a SOC 3 report?",
            "<b>SOC 2:</b> A comprehensive, confidential technical audit report intended for management, regulators, and verified enterprise business clients.<br><br><b>SOC 3:</b> A publicly distributable summary of the SOC 2 audit with executive findings that contains no confidential internal system details.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.5 Audits"
        ),
        (
            "What is the difference between Risk Appetite and Risk Tolerance?",
            "<b>Risk Appetite:</b> The broad, high-level amount of risk an organization is willingly prepared to pursue or retain in pursuit of strategic goals.<br><br><b>Risk Tolerance:</b> The acceptable level of variation or boundary around specific organizational objectives.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.2 RiskManagement"
        ),
        (
            "What are the 5 Trust Services Criteria evaluated in a SOC 2 audit?",
            "1. <b>Security</b> (Common Criteria - Mandatory)<br>2. <b>Availability</b><br>3. <b>Confidentiality</b><br>4. <b>Processing Integrity</b><br>5. <b>Privacy</b>",
            "SY0-701 SY0-701::Domain5 SY0-701::5.5 Audits"
        ),
        (
            "What is PCI DSS and what data does it protect?",
            "<b>Payment Card Industry Data Security Standard:</b> Security standard governing any organization handling <b>Cardholder Data (CHD)</b>, requiring encryption of PANs, network firewalls, vulnerability scanning, and access restrictions.",
            "SY0-701 SY0-701::Domain5 SY0-701::5.4 Compliance"
        ),

    ]
    return cards

if __name__ == "__main__":
    print(f"Domain 5: {len(get_domain5_notes())} notes, {len(get_domain5_flashcards())} cards")
