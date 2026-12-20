# L05 — Baseline Measurement, Guardrails & Mix Distortion

## Client Decision

Operations says *"Our average handling time is about 18 minutes."* Can you use a single overall average as your pilot success metric, or will ticket-mix shifts (Simpson's Paradox) fool you into thinking the pilot succeeded—or failed—when nothing changed?

## Terminology & First Principles

- **Primary Outcome Metric:** The operational lever you aim to move (e.g., **stratified `active_touch_min`** per adopted case).
- **Guardrail Metrics:** Hard quality/safety ceilings that **must not regress** while chasing speed (escalation rate, unsupported recommendation rate, reopening rate, PII leakage = 0).
- **Simpson's Mix Distortion:** When the ratio of `standard` vs. `complex` tickets shifts between baseline and pilot months, the unstratified overall mean can move dramatically even if per-segment handling time never changed!

### Stratified Measurement & Guardrail Architecture

```mermaid
flowchart TD
    RAW["Raw Ticket Log<br/>(shared/data/m01_tickets.csv, n=12)"] --> SPLIT{"Stratify by Complexity<br/>& Closure Status"}
    SPLIT -->|"Standard (n=7)"| S1["Mean Active Touch = 13.00 min"]
    SPLIT -->|"Complex (n=5; 4 closed)"| S2["Mean Active Touch = 26.00 min<br/>(Closed only: 25.50 min)"]
    SPLIT -->|"Guardrails"| G["Escalation: 33.33% (4/12)<br/>Unsupported Rec: 16.67% (2/12)<br/>Reopen Rate: 18.18% (2/11 closed)"]
    S1 --> TARGET["Pilot Target:<br/>Save >= 4.0 net min/adopted case<br/>WITHOUT breaching any guardrail"]
    S2 --> TARGET
    G --> TARGET
```

## Formulas & Exact Verified Worked Example (`shared/data/m01_tickets.csv`)

1. **Overall Mean Active Touch (`n = 12`):**
   $$\bar{t}_{\text{all}} = \frac{\sum_{i=1}^{12} t_i}{12} = \frac{221\text{ min}}{12} = 18.42\text{ min}$$
2. **Stratified Means:**
   - Standard (`n = 7`): $\bar{t}_{\text{std}} = 13.00\text{ min}$
   - Complex (`n = 5`): $\bar{t}_{\text{cplx}} = 26.00\text{ min}$ (or `25.50 min` across `n = 4` closed complex tickets, excluding open `TKT-005`)
3. **Closed-Only Denominator Hygiene (`n = 11`, excluding open `TKT-005`):**
   - Closed mean active touch = `17.55 min`
   - Reopening rate = $\frac{2}{11} = 18.18\%$ (an open ticket cannot yet be reopened!)
4. **Other Guardrails (`n = 12`):**
   - Escalation rate = $\frac{4}{12} = 33.33\%$
   - Unsupported recommendation rate = $\frac{2}{12} = 16.67\%$

**Why Denominator Discipline Matters:** If a second team computes reopening rate as `2/12 = 16.67%` while your team computes `2/11 = 18.18%`, leadership will argue over arithmetic instead of making a Go/No-Go decision. Every metric in `deliverables/metric-dictionary.csv` therefore locks its exact numerator, denominator, exclusion filter, and data owner.

## Where It Fails & Anti-Patterns

1. **Speed Without Guardrails:** Analysts blindly click "Approve" in 30 seconds to hit a speed bonus, causing unsupported recommendations and reopens to double.
2. **Unstratified A/B Comparisons:** Comparing a holiday week (80% standard tickets) against a fraud-spike week (60% complex tickets) without stratifying.

## Hands-On Exercise

Compute what the overall mean active touch would become if ticket mix shifted from `7 standard / 5 complex` to `9 standard / 3 complex` while true segment means stayed fixed at `13.00 min` and `26.00 min` (answer: `16.25 min`—a fake `2.17 min` "improvement" with zero real productivity gain!). Inspect [`../deliverables/metric-dictionary.csv`](../deliverables/metric-dictionary.csv).
