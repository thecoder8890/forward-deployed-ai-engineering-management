# Guided Lab: 12-Ticket Baseline & Bounded Pilot Recommendation

## Inputs
- Ticket dataset: [`shared/data/m01_tickets.csv`](../../../shared/data/m01_tickets.csv) (12 fictional records).
- Blank template: [template-charter.md](./template-charter.md).
- Reference solution: [completed-charter.md](./completed-charter.md).

## Client Email *(Fictional)*
> **From:** VP of Card Operations, Meridian Retail Bank  
> **Subject:** Dispute queue backlog  
> "Our dispute team is overwhelmed. Average ticket time is way too high and customers are complaining about slow duplicate-charge answers. Can you build an AI agent next month to auto-resolve these tickets?"

## Step-by-Step Instructions

1. **Inspect data quality:** Open `shared/data/m01_tickets.csv` and identify:
   - Missing timestamp (`TKT-005` has empty `closed_at`).
   - Interrupted work (`TKT-004` has 120 min elapsed after pickup, but only 16 min `active_touch_min` due to 104 min customer wait).
   - Reopened & unsupported tickets (`TKT-003`, `TKT-010`).
2. **Compute baseline metrics** (you may verify with Python):
   ```bash
   python3 -c "import csv; rows=list(csv.DictReader(open('shared/data/m01_tickets.csv'))); print('n=',len(rows),'sum_touch=',sum(int(r['active_touch_min']) for r in rows))"
   ```
3. **Identify information gaps** in the VP's email (no distinction between active touch vs. wait time, no guardrail metrics, no refund authority boundary, no compliance sign-off).
4. **Fill in [template-charter.md](./template-charter.md)** with a bounded read-first/draft-only pilot recommendation.

## Expected Results & Answer Key
- **All 12 tickets:** Mean `active_touch_min` = `221 / 12 = 18.42 min`. Stratified: Standard (`n=7`) = `13.00 min`; Complex (`n=5`) = `26.00 min`.
- **Closed tickets only (`n=11`, excluding `TKT-005`):** Mean `active_touch_min` = `193 / 11 = 17.55 min`. Stratified: Standard (`n=7`) = `13.00 min`; Complex (`n=4`) = `102 / 4 = 25.50 min`.
- **Queue wait (all 12):** Mean = `26.25 min` (`TKT-001` = 20 min wait / 14 min touch; `TKT-007` = 50 min wait / 30 min touch).
- **Escalation rate:** `4 / 12 = 33.33%`.
- **Unsupported recommendation rate:** `2 / 12 = 16.67%`.
- **Reopening rate:** `2 / 11 = 18.18%` (closed denominator) or `2 / 12 = 16.67%` (all-ticket denominator—acceptable if explicitly documented).

## Failure Cases & Troubleshooting
- **Failure:** Using `closed_at - created_at` as handling time inflates `TKT-004` to 135 min instead of 16 min active touch.
- **Pass criteria:** Every metric states its exact denominator, `TKT-005` is handled explicitly, and auto-refunds are excluded from pilot scope.
