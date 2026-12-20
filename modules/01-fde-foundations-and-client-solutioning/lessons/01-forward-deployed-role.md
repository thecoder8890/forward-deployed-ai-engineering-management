# L01 — The Forward Deployed Engineer (FDE) Role & Ownership Boundaries

## Client Decision

Meridian Retail Bank's Head of Operations opens Week 1 with a vague mandate: *"Our card-dispute analysts are overwhelmed. Build us an AI assistant that cuts handling time in half by next quarter."* Before writing a single line of Python, you must decide what you own as a Forward Deployed Engineer (FDE) versus what belongs to Operations, Compliance, and Platform Engineering.

## Terminology & First Principles

A **Forward Deployed Engineer (FDE)** embeds directly with client operators and domain experts to translate messy operational workflows into production AI software with measurable business outcomes. Unlike a pure research ML engineer (who optimizes offline benchmarks) or a traditional IT consultant (who delivers slide decks), the FDE owns the **last mile**: data reality, human workflow adoption, evaluation rigor, and safe production handoff.

*Java / Spring Boot Parallel:* If a standard backend team builds a reusable `OrderService` behind a clean OpenAPI spec handed down by Product, an FDE sits beside warehouse operators, discovers why 18% of orders fail due to undocumented manual workarounds, ships a vertical slice in Spring Boot/Python to fix the real bottleneck, and proves the latency/error drop with production telemetry.

### FDE Operating Loop

```mermaid
flowchart LR
    D["1. Embed & Discover<br/>(Shadow Analysts, Inspect Tickets)"] --> S["2. Scope & Baseline<br/>(One-Page Charter + Guardrails)"]
    S --> B["3. Build Vertical Slice<br/>(Ingest -> RAG -> HITL Approval)"]
    B --> E["4. Evaluate & Harden<br/>(24-Case Eval + Rollback + Risk)"]
    E --> H["5. Adopt & Hand Off<br/>(Reverse-Shadowing -> Client Ops)"]
    H -.->|"Feedback & Phase 2 CRs"| D
```

## Role Comparison Matrix

| Role | Primary Output | Accountability | Where It Fails Without FDE Discipline |
| :--- | :--- | :--- | :--- |
| **Forward Deployed Engineer (FDE)** | Production AI slice + verified operational impact | End-to-end outcome, adoption, safe handoff | Over-promising or absorbing unowned client compliance duties |
| **Core ML / Research Engineer** | Models, weights, offline accuracy metrics | Benchmark F1 / perplexity | Ships models that ignore messy ERP schemas or human review latency |
| **Management Consultant** | Strategy deck, target operating model | Executive alignment | Stops before real data pipelines, edge cases, and rollback reality |
| **Platform / SRE Engineer** | Cloud runtime, CI/CD, IAM, observability | Uptime, security posture, SLOs | Lacks domain context on policy grounding or abstention thresholds |

## Worked Example — Boundary Assignment on `CASE-0042`

- **Input:** Analyst asks why customer sees two `INR 1,250` charges at `DEMO-STORE` (`TX-100` pending, `TX-101` settled).
- **Step 1 (FDE owns):** Build deterministic ingestion (`M03`), policy-cited RAG (`M04`), and human-approval state machine (`M05`) so the assistant cites `POL-DEMO v2 §4.2` and flags `Final posting status of TX-100`.
- **Step 2 (Compliance SME owns):** Certify that `POL-DEMO v2 §4.2` is the legally active policy text and approve the 24-case evaluation rubric.
- **Step 3 (Dispute Ops owns):** Assign `AUTHORIZED_REVIEWERS` (`REV-SENIOR-01`) and enforce that no analyst issues provisional credits automatically.
- **Interpretation:** Splitting ownership prevents the FDE from acting as an unauthorized bank compliance officer while keeping end-to-end technical delivery accountable.

## Where It Fails & Anti-Patterns

1. **Heroic Solo Coding:** Building a slick prototype in isolation for 6 weeks without shadowing an analyst; when shown in Week 7, it misses `pending` vs. `settled` states completely.
2. **Unbounded "Yes" Culture:** Accepting Compliance's verbal policy interpretations without written sign-off or absorbing core-banking ledger mutations (`CR-01`) into Phase 1.
3. **Permanent Dependency:** Leaving no runbooks or reverse-shadowing drills so the system breaks the week after the FDE rolls off.

## Hands-On Exercise

Review [`../deliverables/problem-statement.md`](../deliverables/problem-statement.md) and list two responsibilities that remain strictly with Meridian's Compliance/Legal team even after the FDE ships the pilot. Check your reasoning against [`../assessment/solutions.md`](../assessment/solutions.md).
