# Module 01 Assessment (40 Points)

- **Part A — Multiple Choice:** 8 questions × 1 pt = **8 points**
- **Part B — Scenario Analysis:** 3 questions × 4 pts = **12 points**
- **Part C — Practical Task:** 1 deliverable = **20 points**

## Part A: Multiple Choice (8 Points)

1. **Q1 (1 pt):** What most clearly distinguishes a Forward Deployed Engineer from a traditional backend SWE working off a sprint backlog?
   - A) FDEs never write production tests.
   - B) FDEs embed with client teams to scope ambiguous operational problems, ship production workflows, and own adoption outcomes.
   - C) FDEs only deliver strategy slide decks.
   - D) FDEs replace the client's compliance officer.

2. **Q2 (1 pt):** In a RACI matrix for a regulated bank pilot, why should Compliance hold explicit veto authority (`A`) on data access and release gates?
   - A) To slow down engineering velocity permanently.
   - B) Because regulatory non-compliance can halt the entire deployment regardless of speed.
   - C) So engineering does not need to write unit tests.
   - D) Because Compliance writes the Python code.

3. **Q3 (1 pt):** Which discovery question is least leading?
   - A) "Wouldn't an LLM assistant save you 10 minutes per ticket?"
   - B) "Don't you agree the current search tool is broken?"
   - C) "Walk me through the last duplicate-charge ticket you handled and where you spent the most time."
   - D) "Should we use GPT or Claude for your CRM?"

4. **Q4 (1 pt):** `TKT-004` was picked up at `10:15`, closed at `12:15`, and had `16 min` of active analyst work while waiting `104 min` for a customer receipt. What is the maximum time an internal AI drafting tool can directly compress on `TKT-004`?
   - A) 135 minutes
   - B) 120 minutes
   - C) 104 minutes
   - D) 16 minutes

5. **Q5 (1 pt):** Overall AHT falls from 19.0 min to 15.8 min while *both* standard and complex ticket AHT increase by 1 minute. What caused this?
   - A) AI hallucination
   - B) Mix-shift distortion (Simpson's paradox) from a higher share of standard tickets
   - C) Database indexing speedup
   - D) Lower queue wait time

6. **Q6 (1 pt):** If average handling time falls by 25% during a pilot while 14-day ticket reopenings double, what should the FDE recommend?
   - A) Declare victory and expand to 100% of agents immediately.
   - B) Pause expansion, inspect reopened tickets for unsupported/premature closures, and treat the guardrail breach as a stop/investigation trigger.
   - C) Remove reopening rate from the dashboard.
   - D) Increase LLM temperature.

7. **Q7 (1 pt):** Why is approving refunds explicitly excluded from the Meridian assistant's scope?
   - A) Python cannot handle currency arithmetic.
   - B) Probabilistic model outputs carry financial and regulatory liability when mutating account balances without licensed human authority.
   - C) Refunds are too rare to matter.
   - D) The CRM has no REST API.

8. **Q8 (1 pt):** In `m01_tickets.csv`, `TKT-005` has a missing `closed_at` timestamp. How should an auditable metric dictionary handle it?
   - A) Silently fill `closed_at` with `picked_up_at`.
   - B) Delete the row without mentioning it.
   - C) Document an explicit exclusion/quarantine rule for closed-ticket metrics (`n=11`) while still counting it in total intake (`n=12`).
   - D) Set `active_touch_min` to 0.

## Part B: Scenario Questions (12 Points)

- **S1 (4 pts):** The Operations Sponsor insists on launching live CRM writes in Week 4, while Compliance insists on a 3-month audit first. Propose a concrete two-stage governance compromise and state what evidence unlocks Stage 2.
- **S2 (4 pts):** A telecom client asks for a "churn prediction AI." After shadowing 3 retention agents, you discover agents already know who will churn, but discount approvals take 48 hours. What do you recommend and why?
- **S3 (4 pts):** Your pilot dashboard shows overall AHT dropped 15%, but repeat contacts rose 6 percentage points. Which specific evidence must determine whether the pilot continues?

## Part C: Practical Task (20 Points)
Using `shared/data/m01_tickets.csv`, compute the full baseline table (`MET-01`..`MET-04`, stratified AHT, and queue wait) and complete a 1-page engagement charter using [labs/template-charter.md](../labs/template-charter.md) for Meridian Retail Bank.
