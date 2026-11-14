# Video 010: Change Management – RFCs, CAB & Impact Analysis

**Video Link:** [▶️ Watch Video #010 on YouTube](https://www.youtube.com/watch?v=48wRbMdHFVI&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=10)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 02 - Physical Security, Deception & Change Management|Day 02: Physical Security, Deception & Change Management]]  
**CompTIA Objective:** **1.3 Explain the importance of change management processes and their impact on security.**

---

## 🎯 What is Change Management?

**Change Management** is a structured, formal process for introducing modifications, updates, patches, and architectural adjustments to IT systems, networks, and software while minimizing disruptions and maintaining security integrity.

### Why is Change Management a Critical Security Function?
- **Prevents Unintended Outages:** An uncoordinated firewall rule or router update could inadvertently sever connectivity to critical business applications.
- **Prevents Security Regressions:** Unchecked system updates could re-enable deprecated, insecure protocols (e.g., Telnet, SMBv1) or weaken cipher suites.
- **Maintains Audit Compliance:** Regulations (e.g., PCI-DSS, SOC 2, HIPAA, ISO 27001) require organizations to prove that every production change was documented, authorized, tested, and reviewed.

---

## 🔄 The Change Management Lifecycle

```
┌─────────────────────────────────────────────────────────────────────────┐
│ 1. Request for Change (RFC) Submission                                  │
│    • Business Purpose  • Scope  • Risk Assessment  • Rollback Plan      │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 2. Change Advisory Board (CAB) Review & Impact Analysis                 │
│    • Cross-functional evaluation of risk, conflict, and security impact │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 3. Pre-Implementation Testing (Sandbox / Staging Environment)           │
│    • Verify functionality, security controls, and backward compatibility│
└────────────────────────────────────┬────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 4. Implementation during Scheduled Maintenance Window                   │
│    • Success? ──► Complete Implementation                               │
│    • Failure? ──► Execute Tested Rollback (Backout) Plan Immediately    │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ 5. Post-Implementation Review (PIR) & Documentation Updates             │
│    • Verify stability, update CMDB baselines, document lessons learned  │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 📋 Components of a Request for Change (RFC)

Every non-trivial modification to an IT environment begins with an **RFC document**. An RFC must detail:

1. **Description and Business Justification:** Exactly what is changing and why it is necessary for the organization.
2. **Scope of the Change:** Specific servers, IP subnets, software versions, or database tables impacted.
3. **Risk & Security Impact Assessment:** Potential side effects, vulnerability risks, compliance impact, and probability of failure.
4. **Testing Results:** Evidence of successful verification in an isolated laboratory or staging environment.
5. **Implementation Procedure:** Step-by-step technical instructions for engineers executing the change.
6. **Maintenance Window & Downtime Expectation:** Scheduled date/time of execution to prevent impacting business hours.
7. **Rollback / Backout Plan (Mandatory):** Detailed, tested instructions for completely reverting the system to its original stable baseline if errors or unforeseen problems occur.

---

## 👥 The Change Advisory Board (CAB)

The **Change Advisory Board (CAB)** is a cross-functional committee responsible for reviewing, evaluating, prioritizing, and approving or rejecting proposed changes.

### Key Members of the CAB:
- **Cybersecurity Representative:** Evaluates changes against security baselines, encryption standards, and threat surface impacts.
- **Infrastructure / Network Team:** Checks for routing conflicts, bandwidth demands, and dependency issues.
- **Application Development Leads:** Ensures code compatibility and API stability.
- **Business Stakeholders / Operations Managers:** Determines business impact and optimal maintenance scheduling.

### Emergency Change Advisory Board (ECAB):
- A streamlined, rapid-response subset of the CAB empowered to approve urgent, unscheduled emergency changes (e.g., patching a zero-day vulnerability under active exploitation or recovering from a severe datacenter outage).
- The full formal paperwork and post-incident review are completed retrospectively once the emergency is stabilized.

---

## 🚦 Types of Changes

| Change Type | Characteristics | Risk Level | Approval Required | Exam Example |
| :--- | :--- | :--- | :--- | :--- |
| **Standard Change** | Routine, repetitive, well-documented, follows established procedure with proven low risk. | Low | **Pre-Approved** (no CAB meeting needed) | Monthly workstation OS patching; adding a standard user mailbox. |
| **Normal Change** | Non-trivial modification affecting production infrastructure, requiring evaluation and planning. | Medium / High | **Full CAB Review & Approval** | Upgrading enterprise core database; migrating firewall hardware. |
| **Emergency Change** | Urgent fix required immediately to prevent catastrophic financial loss, data breach, or restore down service. | Variable (High urgency) | **ECAB / Expedited Review** (retrospective documentation) | Deploying emergency out-of-band firewall rule to block ongoing ransomware attack. |

---

## 🔙 The Rollback (Backout) Plan

> [!IMPORTANT]
> **Why Rollback Plans are a CompTIA Testing Focus:**
> A change proposal must **never** be approved without a validated rollback plan. If an upgrade fails halfway through a maintenance window, the team cannot troubleshoot indefinitely while approaching business hours. The rollback plan defines an explicit **"Point of No Return" (cut-off time)** after which the deployment is aborted and the system is restored to its verified baseline.

---

## ⚠️ Exam Traps & Real-World Nuances

1. **Who Approves Changes?** A technician or system administrator *does not* approve their own change. Formal authorization requires the **CAB**.
2. **Pre-Approved Changes:** If an exam question asks about a low-risk, repetitive change that does not require a formal CAB meeting each time, the answer is a **Standard Change**.
3. **Emergency Changes:** Emergency changes bypass the standard scheduling window, but they **never** eliminate accountability; documentation and retrospective reviews are required once resolved.

