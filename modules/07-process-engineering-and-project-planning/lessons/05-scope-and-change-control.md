# L05 — Scope Control, Change Requests (`CR-01`) & Executive Escalation

## Client Decision

In Week 6, the Head of Cards asks: *"Since the prototype looks great, can we also add wire-transfer fraud policies and automated provisional credit issuance up to INR 5,000 before the Week 9 pilot?"* How do you protect schedule and regulatory safety without creating executive friction?

## Terminology & First Principles

- **Formal Change Request (CR):** Replaces informal "yes/no" hallway debates with a transparent 1-page trade-off memo showing **baseline scope**, **delta effort**, **schedule slip**, **regulatory risk shift**, and **two clear Sponsor options**.
- **RAG Executive Reporting (Green / Amber / Red):**
  - *Green:* All upcoming gates on track within capacity.
  - *Amber:* Active risk or unresolved executive decision (`CR-01`, SME utilization at `93.3%`) threatening a gate within 2 sprints—requires Sponsor action *now*.
  - *Red:* Hard gate already slipped or SEV-1 blocker active.

### Change Control & Executive Decision Flow (`CR-01`)

```mermaid
flowchart TD
    REQ["Week 6 Scope Request (CR-01):<br/>Add Wire Fraud + Auto Provisional Credit"] --> IMP["Quantify Impact:<br/>+5 Weeks | +13 Story Pts | +24 Eval Cases<br/>Risk Tier: Advisory -> Financial Ledger Write"]
    IMP --> OPT{"Present Sponsor Options<br/>(deliverables/change-request.md)"}
    OPT -->|"Option A (Recommended)"| A["Keep Week 9 Card-Dispute Pilot<br/>Defer CR-01 to Phase 2 Post-ROI"]
    OPT -->|"Option B (Re-Baseline)"| B["Absorb CR-01 Now<br/>Move Pilot to Week 14 + Add Legal/Budget"]
    A --> LOG["Update backlog.csv & weekly-update.md (AMBER -> GREEN)"]
    B --> LOG
```

## Worked Example — Dual-Audience Status Communication (`deliverables/weekly-update.md`)

- **To Executives (30-second scan):** *"Overall status **AMBER**. Technical delivery is GREEN (M05 HITL + M04 eval passed), but unresolved `CR-01` threatens Week 9 launch. **Decision needed by Friday:** approve Option A (defer `CR-01` to Phase 2)."*
- **To Engineering / Ops:** Detailed sprint burn, `capacity.csv` SME hours, and Week 7 action items (M06 rollback + M09 security tests).

## Where It Fails & Anti-Patterns

1. **Silent Scope Absorption:** Saying *"We'll try to squeeze it in"* destroys evaluation rigor, hides a 5-week slip until Week 8, and introduces unapproved ledger-mutation risk.
2. **"Watermelon" Reporting:** Marking weekly updates GREEN on the outside while schedule and compliance risks are RED on the inside.

## Hands-On Exercise

Read [`../deliverables/change-request.md`](../deliverables/change-request.md) and [`../deliverables/weekly-update.md`](../deliverables/weekly-update.md) and draft a 3-sentence verbal response defending Option A to the Head of Cards.
