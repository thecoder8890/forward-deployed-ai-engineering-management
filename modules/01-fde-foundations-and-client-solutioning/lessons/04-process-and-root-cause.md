# L04: Process and Root Cause

**Client decision:** Meridian's CRM export shows `TKT-004` took 135 minutes from creation to closure. Before proposing an AI assistant, you must separate queue wait time, active analyst touch time, external customer wait time, and rework—and test whether a simpler non-AI fix (like a better intake form) solves more of the delay.

## Prerequisites & Glossary
- Completed [L03](./03-discovery-interviews.md).
- Inspect [`shared/data/m01_tickets.csv`](../../../shared/data/m01_tickets.csv).

## Decomposing End-to-End Cycle Time

$$\text{Total Cycle Time} = \text{Queue Wait} + \text{Active Touch Time} + \text{External Wait (Interrupted)} + \text{Rework}$$

### Worked Numerical Example (`TKT-004` vs. `TKT-003` from `m01_tickets.csv`)
- **`TKT-004` (Interrupted work):**
  - Created `10:00`, picked up `10:15` → **Queue Wait = 15 min**.
  - Closed `12:15` (elapsed after pickup = 120 min), recorded `active_touch_min = 16 min` → **External Wait = 104 min** (waiting for customer receipt).
  - **Interpretation:** An AI assistant can only compress the 16 minutes of active touch time; it cannot eliminate the 104-minute customer reply wait.
- **`TKT-003` (Policy-error rework):**
  - Created `09:15`, picked up `10:00` → **Queue Wait = 45 min**.
  - `active_touch_min = 24 min`, `reopened = true`, `unsupported_rec = true` (analyst cited superseded 2024 rule).
  - **Interpretation:** Here, active policy lookup and version verification are directly addressable by retrieval + citation checks.

## Comparing Non-AI vs. AI Interventions First

| Root Cause | Better Intake Form (Non-AI) | Keyword Search Portal (Non-AI) | Grounded RAG Assistant (AI + HITL) |
|---|---|---|---|
| Missing customer receipt (`TKT-004`) | **High impact** — prompts customer at submission | Low impact | Low impact (still must wait) |
| Superseded policy citation (`TKT-003`) | No impact | Medium (analysts still miss exceptions) | **High impact** (filters by `effective_from` + cites section) |
| Missing evidence checklist (`TKT-010`) | Medium impact | Low impact | **High impact** (flags missing `TX-100` settlement state) |
| Build & maintenance cost | Very low | Low | Medium–High (needs evals & governance) |

**Decision:** Combine a **required intake checklist** (non-AI, handles missing receipts) with a **grounded policy-retrieval & draft assistant** (AI + HITL, handles policy version accuracy and structured evidence gaps).

## Where This Fails & How to Detect It
- **Failure mode:** Measuring elapsed clock time (`closed_at - created_at`) as "handling time" and promising a 50% reduction when 75% of elapsed time is external wait.
- **Detection signal:** Pilot analysts love the assistant, yet total ticket turnaround time barely moves.

## Independent Exercise
Compute queue wait time (`picked_up_at - created_at`) and active touch time for `TKT-001` (`CASE-0042`) and `TKT-007` from `shared/data/m01_tickets.csv`. Which bottleneck dominates each? Check your numbers in [labs/guided-lab.md](../labs/guided-lab.md).
