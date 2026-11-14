# Video 011: Technical Change Management – Version Control, CI-CD & Backout Plans

**Video Link:** [▶️ Watch Video #011 on YouTube](https://www.youtube.com/watch?v=H9TYNjcpl-0&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=11)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 02 - Physical Security, Deception & Change Management|Day 02: Physical Security, Deception & Change Management]]  
**CompTIA Objective:** **1.3 Explain the importance of change management processes and their impact on security.**

---

## 🎯 What is Technical Change Management?

While traditional change management focuses on administrative workflows (RFCs and CAB meetings), **Technical Change Management** implements automated tools, technical pipelines, and software controls to enforce change safety, prevent human error, track code modifications, and guarantee reproducibility across environments.

---

## 🐙 Version Control Systems (VCS / Git)

A **Version Control System** tracks every incremental modification made to source code, infrastructure scripts, and configuration files over time.

### Core Security & Technical Features:
- **Immutable Commit History:** Every commit records the exact author, timestamp, commit message, and cryptographic hash of changed lines.
- **Cryptographic Commit Signing (GPG/SSH):** Developers sign commits with their private key, proving non-repudiation and guaranteeing code was not tampered with.
- **Branching & Pull Requests (PRs):** Direct commits to the `main`/`production` branch are blocked. Code changes must be made on feature branches and submitted via PR.
- **Mandatory Peer Code Review:** Requires one or more authorized peers to inspect code for logic flaws, security vulnerabilities, and hardcoded credentials before merging.
- **Tagging & Releases:** Semantic version tags (e.g., `v2.4.1`) allow security teams to audit exactly what code is deployed in production at any point in history.

---

## ⚙️ Automated CI/CD Pipelines (Continuous Integration / Continuous Deployment)

**CI/CD pipelines** automate the testing, building, security scanning, and deployment of technical changes, removing risky manual steps.

```
Developer Push ──► [ Continuous Integration (CI) ] ──► [ Security Gates ] ──► [ Continuous Deployment (CD) ]
                        • Compile code                    • SAST Analysis           • Deploy to Staging
                        • Unit tests                      • Dependency Scanning     • Canary / Blue-Green
                        • Linting checks                  • DAST Scanning           • Production Release
```

### Security Gates in CI/CD:
1. **SAST (Static Application Security Testing):** Analyzes uncompiled source code for vulnerabilities (SQL injection, buffer overflows, insecure deserialization) before the software is built.
2. **DAST (Dynamic Application Security Testing):** Tests the compiled, running application from an external attacker's perspective (evaluating response headers, input fuzzing).
3. **Software Composition Analysis (SCA) / Dependency Scanning:** Scans third-party open-source libraries against known Common Vulnerabilities and Exposures (CVEs) to prevent supply chain attacks.
4. **Secret Scanning:** Automatically detects accidentally committed passwords, private keys, or API tokens, rejecting commits immediately.

---

## 🚀 Advanced Deployment & Rollback Strategies

Technical change management leverages architectural deployment patterns that enable **zero-downtime releases** and **instant rollbacks**:

```
[ Blue / Green Deployment ]

               Load Balancer / Router
                     │         │
          (Traffic)  ▼         ▼  (Idle / Updating)
               [ Blue: v1.0 ]   [ Green: v2.0 ]
                Active Prod      Updated & Tested Staging
                     │
          (Instant Cutover via Router)
                     ▼
               [ Blue: v1.0 ]   [ Green: v2.0 ]
                Standby/Revert   Active Prod
```

### 1. Blue/Green Deployment
- **Mechanism:** Two identical production environments run side by side.
  - **Blue** currently serves live production traffic (version 1.0).
  - The new change (version 2.0) is deployed and fully verified on the isolated **Green** environment.
  - Once verified, the router or load balancer immediately flips live traffic from Blue to Green.
- **Rollback Benefit:** If unexpected bugs appear in production, the load balancer instantly flips traffic back to Blue with **zero downtime**.

### 2. Canary Deployment
- **Mechanism:** The new version is deployed alongside the old version, but only receives a small fraction of real production traffic (e.g., 5%).
- **Verification:** Telemetry, error rates, and CPU load are closely monitored. If healthy, traffic is gradually increased (25% → 50% → 100%).
- **Rollback Benefit:** If an issue arises, the canary instance is terminated, impacting only a tiny percentage of users.

---

## 🧱 Infrastructure as Code (IaC) & Configuration Drift

**Infrastructure as Code (IaC)** defines servers, firewalls, and cloud networks through declarative configuration files (e.g., Terraform, Ansible, CloudFormation).

### 1. Eliminating Configuration Drift
- **Configuration Drift:** The undesirable tendency of systems to deviate from their approved baseline over time due to ad-hoc manual hotfixes, tweaks, or unapproved administrator changes.
- **IaC Solution:** IaC tools continuously compare real-world infrastructure against the declarative Git repository baseline. Any manual change that causes "drift" is detected and automatically overwritten back to the approved state.

### 2. Immutability
- Rather than modifying or patching a live, running server, modern technical change management deploys a fresh server instance with the new update and destroys the old instance (**Immutable Infrastructure**).

---

## 🧪 Environment Separation & Sandboxing

CompTIA SY0-701 emphasizes strict separation between operational tiers:

```
[ Development (Dev) ]  ──►  [ Testing / Staging ]  ──►  [ Production (Prod) ]
  • Unfinished code           • Mirror of Prod            • Live business data
  • Mock / dummy data         • Integration tests         • Strict access control
  • Developer access          • Pre-CAB testing           • Automated deployment only
```

- **Environment Parity:** The Staging environment must mirror Production hardware, OS versions, and patch levels as closely as possible to ensure test validity.
- **Data Sanitization / Data Masking:** Real customer Personally Identifiable Information (PII) or credit card data from Production must **never** be copied directly into Dev/Test environments without irreversible anonymization or masking.

---

## ⚠️ Exam Traps & Real-World Nuances

1. **Blue/Green vs. Canary Deployment:**
   - **Blue/Green:** Deploys two complete environments; switches 100% of traffic at once with instant rollback.
   - **Canary:** Deploys update to a small subset (percentage) of users first to test real-world behavior before broad rollout.
2. **Preventing Configuration Drift:** The primary defense against configuration drift is **Infrastructure as Code (IaC)** paired with automated baseline compliance enforcement.
3. **Data in Testing Environments:** Never allow unmasked, live production PII in development or test sandboxes. Use synthetic or sanitized data.

