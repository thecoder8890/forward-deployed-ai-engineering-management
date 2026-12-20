# L01 — Workflow vs. Autonomous Agent

## Client Decision

An architect proposes giving an autonomous ReAct agent open-ended access to all CRM endpoints so it can *"figure out disputes dynamically."* Before agreeing, you must compare a **fixed deterministic workflow**, a **bounded state-graph agent**, and an **unconstrained autonomous agent** on predictability, call count, cost, and banking safety.

## Prerequisites & Glossary
- [Module 04](../../04-foundation-models-to-production/README.md) and [ReAct / HITL in GLOSSARY.md](../../../GLOSSARY.md).

## Terminology & First Principles

- **Fixed Deterministic Workflow:** Hardcoded linear steps (`Ingest → Retrieve → Draft`). Highest predictability and lowest latency, but no durable pause/resume for multi-hour human approvals.
- **Bounded State-Graph Agent (Selected for Meridian):** Explicit finite state machine (`INTAKE → RETRIEVE → DRAFT → AWAIT_APPROVAL → COMMIT_NOTE | ABSTAIN | REJECTED`) with a hard `max_steps = 5` cap, typed tool contracts, and durable checkpointing.
- **Unconstrained Autonomous Agent:** LLM decides which tools to call in an open loop. High risk of infinite loops, runaway token bills, and unintended CRM mutations in regulated banking.

*Java / Spring Boot Parallel:* Exactly like choosing **Spring Statemachine / Temporal / Camunda BPMN** with explicit state transitions and retry policies over letting an untrusted script invoke arbitrary `@Service` beans via reflection.

### Meridian Bounded State-Graph Workflow (`src/agent_workflow.py`)

```mermaid
stateDiagram-v2
    [*] --> INTAKE: "Analyst submits CASE-0042 / CASE-0043"
    INTAKE --> RETRIEVE: "lookup_case (tenant-scoped)"
    RETRIEVE --> DRAFT: "search_policy (as_of filtered)"
    DRAFT --> ABSTAIN: "insufficient_evidence (CASE-0043)"
    DRAFT --> AWAIT_APPROVAL: "needs_review (CASE-0042, draft_version=1)"
    AWAIT_APPROVAL --> AWAIT_APPROVAL: "revise_draft (draft_version += 1)"
    AWAIT_APPROVAL --> COMMITTED: "Authorized approve (idempotent CRM note)"
    AWAIT_APPROVAL --> REJECTED: "Reviewer reject (0 notes written)"
    AWAIT_APPROVAL --> EXPIRED: "now > expires_at (0 notes written)"
    ABSTAIN --> [*]
    COMMITTED --> [*]
    REJECTED --> [*]
    EXPIRED --> [*]
```

## Decision Matrix

| Dimension | Fixed Non-Agent Baseline | Bounded State-Graph Agent (Selected) | Unconstrained Autonomous Agent |
| :--- | :--- | :--- | :--- |
| **Predictability** | Highest (linear) | **High (explicit transitions + `max_steps=5`)** | Low (arbitrary tool loops) |
| **Tool / LLM Calls** | 1 call | **2–3 bounded calls** | Unbounded without hard caps |
| **Pause / Resume for Human Review** | Not supported natively | **Durable JSON/DB checkpoint** | Fragile in-memory context |
| **Auditability** | Basic logs | **Typed per-step JSONL trace** | Opaque reasoning chains |

## Worked Example — Which Steps Must Stay Deterministic?

1. **Effective-date policy filtering (`as_of`)** — never let an agent "decide" whether `POL-DEMO v1` or `v2` applies.
2. **Transaction state & minor-unit math** (`pending` vs. `settled`, `125000` → `INR 1,250.00`).
3. **Human approval verification & idempotent CRM write** — enforced in Python code, never by a prompt instruction.

## Where It Fails & Anti-Patterns

1. **Using an Agent When a Linear Call Suffices:** Adding agentic loops to a simple read-only FAQ triples latency and token cost for zero accuracy gain.
2. **Missing Step Cap (`max_steps`):** A looping agent retrying a malformed tool call can burn a month's inference budget in 10 minutes.

## Hands-On Exercise

Compare `non_agent_baseline` vs. `controlled_agent` in [`../deliverables/workflow-evaluation.csv`](../deliverables/workflow-evaluation.csv) and explain when you would keep the simpler baseline in production.
