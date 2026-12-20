# L02 — Capacity Released vs. Realized Cash

## Client Decision

Operations reports that saving 4 minutes per adopted dispute frees 400 analyst hours per month. Can the FDE claim 100% of that payroll value as immediate cash savings in the CFO memo?

## The Core Distinction

- **Capacity Released:** Total analyst time freed by the assistant.
  $$\text{Minutes Released/mo} = \text{Cases/mo} \times \text{Adoption Rate} \times \text{Net Minutes Saved/Case}$$
  *Meridian Base Case:* $10,000 \times 0.60 \times 4 = 24,000\text{ min/mo} = 400\text{ hrs/mo}$.
- **Gross Capacity Value:**
  $$\text{Gross Value/mo} = 24,000\text{ min} \times \text{INR } 5/\text{min} = \text{INR } 120,000/\text{mo}$$
- **Realized Cash Benefit (Applying Realization Factor $r$):**
  Saving 4 minutes per ticket across 120 analysts does not automatically reduce headcount by 100% of those hours—some freed time is absorbed by queue spikes, training, or idle gaps. Applying a conservative **50% cash realization factor** ($r = 0.50$, e.g., overtime avoided + deferred hiring):
  $$\text{Realized Benefit/mo} = \text{INR } 120,000 \times 0.50 = \text{INR } 60,000/\text{mo}$$

## Why CFOs Respect Realization Factors

Claiming 100% cash realization is the #1 reason AI business cases get rejected in finance committees. Separating *400 hours of capacity released* from *INR 60,000/month of realized cash* builds immediate executive credibility.

## Exercise

If Meridian's cash realization drops from 50% to 25% (no hiring freeze, only overtime reduction), calculate monthly realized benefit and net operating benefit against INR 30,000/month OpEx. Check [`../deliverables/scenarios.csv`](../deliverables/scenarios.csv).
