# L05: Baselines and Outcomes

**Client decision:** Two months into a pilot, Operations reports that overall Average Handling Time (AHT) dropped from 18.0 minutes to 15.5 minutes—while Finance asks if that gain is real or an artifact of easier tickets entering the queue. You must define auditable metrics and detect mix-shift distortion.

## Prerequisites & Glossary
- Completed [L04](./04-process-and-root-cause.md).
- Inspect [`shared/data/m01_tickets.csv`](../../../shared/data/m01_tickets.csv).

## Four Core Metrics (With Exact Formulas)

Every metric must specify **population**, **numerator**, **denominator**, **time window**, and **owner** so a second team reproduces the identical number:

1. **Active Handling Time (`MET-01`, minutes):**
   $$\text{AHT} = \frac{\sum \text{active\_touch\_min}}{\text{count of tickets with valid active\_touch\_min}}$$
2. **Escalation Rate (`MET-02`, %):**
   $$\text{Escalation Rate} = \frac{\text{tickets where escalated = true}}{\text{total tickets in window}} \times 100$$
3. **Unsupported Recommendation Rate (`MET-03`, % — Guardrail):**
   $$\text{Unsupported Rate} = \frac{\text{audited tickets with uncited or superseded-policy advice}}{\text{total audited tickets}} \times 100$$
4. **Customer Reopening Rate (`MET-04`, % — Guardrail):**
   $$\text{Reopening Rate} = \frac{\text{closed tickets reopened within 14 days}}{\text{total closed tickets in window}} \times 100$$

## Worked Example: Mix-Shift Distortion (Simpson's Paradox)

Suppose **standard** tickets take 12 min and **complex** tickets take 26 min.
- **Month 1 (Baseline):** 50% standard (500 tickets) + 50% complex (500 tickets):
  $$\text{Overall AHT} = \frac{500(12) + 500(26)}{1000} = \frac{19,000}{1000} = 19.0\text{ min}$$
- **Month 2 (Pilot):** Suppose the AI assistant actually made *both* groups 1 minute **slower** (standard = 13 min, complex = 27 min), **but** a seasonal promo shifted the mix to 80% standard (800) + 20% complex (200):
  $$\text{Overall AHT} = \frac{800(13) + 200(27)}{1000} = \frac{15,800}{1000} = 15.8\text{ min}$$

**Interpretation:** Overall AHT fell by 3.2 minutes even though performance got *worse* in every segment! **Rule:** Always report AHT **stratified by complexity** (`standard` vs. `complex`) alongside the overall average.

## Worked Baseline From `shared/data/m01_tickets.csv` (12 Records)
- All 12 tickets have `active_touch_min` (sum = `14+12+24+16+28+11+30+15+13+26+10+22 = 221 min`).
  - Overall mean `active_touch_min` across all 12 = `221 / 12 = 18.42 min`.
  - Excluding `TKT-005` (missing `closed_at`), 11 closed tickets sum to `193 min` → `193 / 11 = 17.55 min`.
  - Stratified (all 12): **7 standard** (`14+12+16+11+15+13+10 = 91 min` → **13.00 min**); **5 complex** (`24+28+30+26+22 = 130 min` → **26.00 min**).
- **Escalation rate:** `4 / 12 = 33.33%` (`TKT-003, 005, 007, 010`).
- **Unsupported recommendation rate:** `2 / 12 = 16.67%` (`TKT-003, 010`).
- **Reopening rate:** `2 / 11 = 18.18%` of closed tickets (or `2 / 12 = 16.67%` of all tickets—always state the denominator!).

## Where This Fails & How to Detect It
- **Failure mode:** Reporting AHT without guardrails (`MET-03`, `MET-04`). Analysts rush closures to hit AHT targets, causing repeat contacts to spike.
- **Detection signal:** AHT drops while `MET-04` (reopening rate) rises—this triggers a pilot pause, not a celebration.

## Independent Exercise
Calculate the stratified mean `active_touch_min` for closed tickets only (`n = 11`, excluding `TKT-005`) and check whether the complex-ticket mean changes. Verify in [deliverables/metric-dictionary.csv](../deliverables/metric-dictionary.csv).
