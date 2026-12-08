# Video 035: Cloud-Specific Vulnerabilities – Shared Responsibility, APIs & Storage

**Video Link:** [▶️ Watch Video #035 on YouTube](https://www.youtube.com/watch?v=V2DCYO-sWRQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=35)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 06 - Web Application Attacks (OWASP Top 10)|Day 06: Web Application Attacks (OWASP Top 10)]]  
**CompTIA Objective:** **2.3 Explain various types of vulnerabilities (Cloud-Specific Vulnerabilities).**

---

## ☁️ The Shared Responsibility Model (Root of Most Cloud Breaches)

Cloud security is split between the **Cloud Service Provider (CSP)** (*security OF the cloud*: physical datacenters, hypervisors, network fabric) and the **Customer** (*security IN the cloud*: data, IAM permissions, encryption keys, firewall rules, and OS patches depending on service model).

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                     SHARED RESPONSIBILITY BY CLOUD MODEL                     │
├───────────────────────────┬──────────────────┬──────────────────┬────────────┤
│ Security Layer            │       IaaS       │       PaaS       │    SaaS    │
├───────────────────────────┼──────────────────┼──────────────────┼────────────┤
│ Customer Data & Content   │     Customer     │     Customer     │  Customer  │
│ IAM / Accounts / MFA      │     Customer     │     Customer     │  Customer  │
│ Application Code / Config │     Customer     │     Customer     │    CSP     │
│ Guest OS & Patching       │     Customer     │       CSP        │    CSP     │
│ Hypervisor & Physical HW  │       CSP        │       CSP        │    CSP     │
└───────────────────────────┴──────────────────┴──────────────────┴────────────┘
```

> [!IMPORTANT]
> **CompTIA Rule:** No matter whether you use **IaaS, PaaS, or SaaS**, the **Customer is ALWAYS responsible for securing their own Data, Accounts, and Identity/Access Permissions (IAM)**.

---

## 🚨 High-Yield Cloud-Specific Vulnerabilities

| Cloud Vulnerability | How It Happens | Real-World Impact | Primary Mitigation |
| :--- | :--- | :--- | :--- |
| **Misconfigured Cloud Storage** | Leaving AWS S3 buckets, Azure Blobs, or GCP buckets set to **Public Read/Write** without encryption. | Massive public data breaches exposing millions of customer records/backups. | Block Public Access globally, enforce KMS encryption, deploy **CSPM**. |
| **Insecure APIs & Interfaces** | Cloud control planes are managed entirely via REST APIs; broken authentication, missing rate limits, or exposed API keys give attackers full cloud admin control. | Automated bulk data exfiltration, spinning up crypto-mining instances. | Strong OAuth2/JWT auth, API Gateways, least-privilege scopes, key rotation. |
| **Over-Permissive IAM & Exposed Keys** | Hardcoding cloud access keys (`AKIA...`) in public GitHub repos or assigning wildcard admin roles (`Action: "*", Resource: "*"`). | Complete cloud account takeover within minutes of a Git push. | **Secret Scanning**, short-lived IAM roles/tokens, **Principle of Least Privilege**, MFA. |
| **Metadata Service Abuse (IMDS via SSRF)** | Attackers exploit SSRF on a cloud VM to query `http://169.254.169.254` and steal temporary IAM instance credentials. | Lateral movement across cloud databases and storage buckets. | Enforce **IMDSv2** (requires session token header) and strict SSRF validation. |
| **Multi-Tenancy & Resource Sharing** | Multiple customers share physical servers and networks; hypervisor flaws or misconfigured VPC peering risk cross-tenant leaks. | Data exposure between neighboring cloud tenants. | Dedicated hosts for regulated data, strong encryption with customer-managed keys (CMK). |
| **Shadow Cloud / Lack of Visibility** | Teams deploy unauthorized SaaS or dev cloud accounts outside corporate governance. | Unmonitored sensitive data exfiltration and compliance violations. | **CASB (Cloud Access Security Broker)** and centralized cloud organization policies. |

---

## 🛡️ Cloud Security Tooling (Exam Vocabulary)

- **CSPM (Cloud Security Posture Management):** Continuously scans cloud configurations (AWS/Azure/GCP) to automatically detect and remediate **misconfigurations** (e.g., public S3 buckets, open `0.0.0.0/0` SSH security groups, disabled CloudTrail logging).
- **CASB (Cloud Access Security Broker):** Sits between users and cloud SaaS applications to discover **Shadow IT**, enforce DLP policies, and block risky file sharing.
- **CWPP (Cloud Workload Protection Platform):** Secures running cloud VMs, containers, and serverless functions against runtime attacks and vulnerabilities.
- **Infrastructure as Code (IaC) Security Scanning:** Audits Terraform/CloudFormation templates in CI/CD *before* misconfigured cloud resources are ever deployed.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *Under the Shared Responsibility Model, what is the customer ALWAYS responsible for across IaaS, PaaS, and SaaS?* Their **Data, Accounts, and IAM access controls**.
2. *What is the #1 cause of cloud data breaches?* **Customer misconfigurations** (such as publicly exposed S3 storage buckets or overly permissive security groups).
3. *Which security tool continuously detects and auto-remediates cloud misconfigurations like public storage buckets?* **CSPM (Cloud Security Posture Management)**.
4. *Which security tool discovers Shadow IT SaaS apps and enforces cloud DLP?* **CASB (Cloud Access Security Broker)**.
5. *Why are APIs such a critical attack surface in cloud computing?* Every cloud provisioning, storage, and administrative control plane action is exposed through **API endpoints**.
