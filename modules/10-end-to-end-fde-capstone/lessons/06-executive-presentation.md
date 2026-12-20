# L06 — Executive Presentation, 100-Point Rubric & Scale Decision

## Client Decision

How do you close the Steering Committee meeting with an unambiguous **Go / Conditional-Go / No-Go** recommendation—and verify your capstone clears the official **100-point `40 / 30 / 30` grading rubric**?

## Terminology & First Principles

Every FDE capstone is scored across three balanced pillars totaling **100 points** (`deliverables/scorecard.csv`):
- **Technical Delivery (40 pts):** Integration (12), Evaluation (10), Reliability & Rollback (8), Approval & Access (6), Reproducibility & Honesty (4).
- **Client Communication (30 pts):** Problem Framing (8), Architecture Trade-Offs (6), Live Demo (6), Objections & Viva (5), Clear Decision Request (5).
- **Economic Case (30 pts):** Assumptions (8), Calculations (8), Scenarios (6), Capacity vs. Cash (4), Recommendation & Stop-Loss (4).

### Capstone Decision Matrix & 100-Point Rubric Balance

```mermaid
flowchart TD
    RUB["100-Point Capstone Evaluation<br/>(Pass >= 80/100 & >= 70% per pillar)"] --> T["Technical Delivery: 40 pts<br/>(run_demo.py, M04 eval, M06 rollback, M09 controls)"]
    RUB --> C["Client Communication: 30 pts<br/>(M01 baseline, ADR, 4-beat demo, 15-Q viva)"]
    RUB --> E["Economic Case: 30 pts<br/>(M08 28.57%/21.43% ROI, capacity vs. cash, stop-loss)"]
    T --> DEC{"Executive Verdict<br/>(deliverables/final-recommendation.md)"}
    C --> DEC
    E --> DEC
    DEC -->|"All Local Gates Pass;<br/>CTL-07 & Cloud CI Pending"| COND["CONDITIONAL GO (Current Recommendation)<br/>Approve INR 300k Setup + Hold Live PII Until CTL-07"]
    DEC -->|"Any Safety / Abstention Gate Fails"| NOGO["NO-GO / PAUSE & REMEDIATE"]
```

## Worked Example — Named Sign-Off Block (`deliverables/final-recommendation.md`)

Never end a pitch with *"Let us know what you think!"* Close with explicit named sign-offs:
- **Executive Sponsor (Head of Retail Ops):** Approve Phase 1 Charter & `CR-01` deferral (Week 12 + 2d).
- **CFO:** Approve `INR 300,000` Fixed-Fee Stage-Gate setup + `INR 30,000/mo` OpEx cap (Week 12 + 3d).
- **DPO:** Execute `CTL-07` production DPA review prior to connecting live customer PII.
- **VP Platform Engineering:** Schedule Docker/Terraform CI verification & CAB slot (Week 12 + 5d).

## Where It Fails & Anti-Patterns

1. **Over-Indexing on Code While Neglecting Economics or Governance:** Scoring `38/40` on Technical Delivery but `14/30` on Economics (by claiming 100% cash realization) fails an executive steering vote.
2. **Omitting Untested Scope Disclosures:** Always separate verified offline Python results from pending Docker, PySpark, cloud IaC, live LLM, and legal DPO sign-offs.

## Hands-On Exercise

Self-score your end-to-end work against [`../deliverables/scorecard.csv`](../deliverables/scorecard.csv) and compare your deductions against [`../assessment/solutions.md`](../assessment/solutions.md).
