# L06: Build, Buy, or Adapt

**Client decision:** Meridian's Steering Committee asks you to compare three options: (1) **Buy** a turnkey SaaS AI helpdesk vendor, (2) **Build** a custom RAG + HITL service in-house on bank VPC, or (3) **Adapt** an open-source orchestration stack inside the bank's VPC using a private-endpoint foundation model. You must score them quantitatively, test sensitivity, and write `ADR-001`.

## Prerequisites & Glossary
- Completed [L01](./01-requirements-to-design.md)–[L05](./05-enterprise-integration.md).
- Inspect [deliverables/option-matrix.csv](../deliverables/option-matrix.csv) and [deliverables/adr-001.md](../deliverables/adr-001.md).

## Weighted Decision Matrix (Scale 1–5; Weights Sum to 1.00)

$$\text{Weighted Score} = \sum_{i} w_i \cdot s_i$$

| Criterion | Weight ($w_i$) | Option 1: Turnkey SaaS (Buy) | Option 2: Full Custom (Build) | Option 3: Open Stack in VPC (Adapt) |
|---|---:|---:|---:|---:|
| Data residency & VPC control | 0.30 | 2 (0.60) | 5 (1.50) | 5 (1.50) |
| Time to 12-week pilot | 0.25 | 5 (1.25) | 2 (0.50) | 4 (1.00) |
| Auditability & HITL control | 0.25 | 2 (0.50) | 5 (1.25) | 4 (1.00) |
| 18-month total cost | 0.20 | 3 (0.60) | 2 (0.40) | 4 (0.80) |
| **Total Weighted Score** | **1.00** | **2.95** | **3.65** | **4.30** |

## Sensitivity Test (Does Changing One Weight Flip the Winner?)
Suppose the VP of Operations argues **Time to 12-week pilot** should be `0.45` (reducing Data Residency to `0.20`, Auditability to `0.20`, Cost to `0.15`):
- **Option 1 (Buy):** `0.20(2) + 0.45(5) + 0.20(2) + 0.15(3) = 0.40 + 2.25 + 0.40 + 0.45 = 3.50`
- **Option 3 (Adapt):** `0.20(5) + 0.45(4) + 0.20(4) + 0.15(4) = 1.00 + 1.80 + 0.80 + 0.60 = 4.20`

**Interpretation:** Even when speed weight nearly doubles, **Option 3 (Adapt in VPC)** still wins (`4.20` vs. `3.50`), because SaaS fails the hard data-residency and HITL audit constraints. Option 1 would only win if the bank relaxed VPC residency *and* accepted vendor-controlled approval logs.

## Independent Exercise
Recompute the matrix if **Option 2 (Full Custom)** scores `4` on 18-month cost (reusing an existing internal platform team). Does it beat Option 3? Record your check against [deliverables/option-matrix.csv](../deliverables/option-matrix.csv).
