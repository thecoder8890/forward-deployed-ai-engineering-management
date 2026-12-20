# L06 — Build vs. Buy vs. Adapt & Architecture Decision Records (ADRs)

## Client Decision

Meridian's Procurement team presents a turn-key SaaS "AI Dispute Suite" vendor alongside your custom Hybrid RAG design. How do you evaluate **Build vs. Buy vs. Adapt** objectively and record the decision in an auditable **Architecture Decision Record (`ADR-001`)**?

## Terminology & First Principles

- **Buy (Turn-Key SaaS):** Fastest to demo, lowest initial engineering effort, but weakest when the bank needs custom policy-version lineage, strict India DPDP data residency, and bespoke CRM approval semantics.
- **Build from Scratch:** Full control, but slow and expensive if you reinvent commodity components (vector indexing, container orchestration, foundational LLMs).
- **Adapt / Hybrid Compose (Recommended for FDEs):** **Buy/consume** commodity layers (foundation models, cloud runtime, secret managers) and **build** the thin, high-differentiation domain layer (policy-version filters, `CASE-0042` business rules, HITL approval gate, evaluation harness).

### Build vs. Buy vs. Adapt Weighted Trade-Off Flow

```mermaid
flowchart LR
    REQ["Client Constraints<br/>(Data Residency, Policy Versioning,<br/>CRM HITL, 12-Week Window)"] --> OPT{"Evaluate Options<br/>(deliverables/option-matrix.csv)"}
    OPT -->|"Option 1: Turn-Key SaaS"| S1["Fast Demo<br/>Weak Data Residency & Lock-In"]
    OPT -->|"Option 2: Pure Custom Build"| S2["Full Control<br/>Exceeds 12-Week & INR 300k Cap"]
    OPT -->|"Option 3: Hybrid Adapt (Selected)"| S3["Commodity Runtime + Custom Domain Gate<br/>Meets 12-Week, Audit & ROI Gates"]
    S3 --> ADR["Record in ADR-001<br/>(Context, Decision, Consequences, Revisit Triggers)"]
```

## Worked Example — Sensitivity Check on `ADR-001`

Suppose Governance & Auditability carries weight `35%`, Time-to-Pilot `25%`, Total Cost `20%`, and Extensibility `20%`:
- **Hybrid Adapt (RAG + Custom HITL):** Scores highest (`4.45 / 5.0`) because it pins `POL-DEMO` versions deterministically and keeps PII inside Meridian's boundary.
- **Revisit Trigger (Critical ADR Section):** Every ADR must state *when to reopen the decision*—for example: *"Revisit `ADR-001` if monthly dispute volume exceeds 200,000 cases/month or if Meridian's core CRM vendor releases a native India-hosted policy-versioned RAG module."*

## Where It Fails & Anti-Patterns

1. **Biased Scoring Matrices:** Rigging weights after picking your favorite tool instead of testing whether changing weights by ±10% flips the winner.
2. **Writing ADRs Without Rejected Alternatives:** Six months later, a new VP asks *"Why didn't we just fine-tune?"*—without recorded alternatives and consequences, the team wastes weeks re-debating settled decisions.

## Hands-On Exercise

Compare [`../labs/template-adr.md`](../labs/template-adr.md) against [`../labs/completed-adr.md`](../labs/completed-adr.md) and [`../deliverables/adr-001.md`](../deliverables/adr-001.md), and verify that all revisit triggers are concrete and measurable.
