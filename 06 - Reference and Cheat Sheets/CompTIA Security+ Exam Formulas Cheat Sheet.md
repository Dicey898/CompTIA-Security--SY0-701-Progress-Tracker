# CompTIA Security+ Exam Formulas & Calculations

## 1. Quantitative Risk Assessment Calculations

### A. Single Loss Expectancy (SLE)
$$\text{SLE} = \text{Asset Value (AV)} \times \text{Exposure Factor (EF)}$$
- **Asset Value (AV):** Cost to replace or reconstruct the asset.
- **Exposure Factor (EF):** Decimal percentage of damage caused by the realized threat (0.0 to 1.0).
- *Scenario:* Server worth \$50,000 suffers 20% loss during water leak.
  $$\text{SLE} = \$50,000 \times 0.20 = \$10,000$$

### B. Annualized Loss Expectancy (ALE)
$$\text{ALE} = \text{SLE} \times \text{Annualized Rate of Occurrence (ARO)}$$
- **ARO:** How many times the incident is expected to happen per year.
  - Happens once every 2 years: $\text{ARO} = 0.5$
  - Happens once every 5 years: $\text{ARO} = 0.2$
  - Happens 4 times a year: $\text{ARO} = 4.0$
- *Scenario:* $\text{SLE} = \$10,000$; leaks happen once every 4 years ($\text{ARO} = 0.25$).
  $$\text{ALE} = \$10,000 \times 0.25 = \$2,500 / \text{year}$$

### C. Safeguard Cost-Benefit Calculation
$$\text{Cost Benefit} = (\text{ALE before Safeguard} - \text{ALE after Safeguard}) - \text{Annual Cost of Safeguard}$$
- If Cost Benefit is positive, deploy the safeguard. If negative, the safeguard costs more than the loss it prevents.

---

## 2. Business Continuity & Reliability Metrics
- **RTO (Recovery Time Objective):** Maximum duration system can be down.
- **RPO (Recovery Point Objective):** Maximum age of files that must be recovered (how many hours of data loss are tolerable).
- **MTBF (Mean Time Between Failures):**
  $$\text{MTBF} = \frac{\text{Total Operational Hours}}{\text{Number of Failures}}$$
- **MTTR (Mean Time to Repair):**
  $$\text{MTTR} = \frac{\text{Total Downtime Hours}}{\text{Number of Repairs}}$$
- **Availability Percentage:**
  $$\text{Availability} = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} \times 100\%$$
