# L01: Workflow or Agent

**Client decision:** An architect proposes giving an autonomous ReAct agent open-ended access to all CRM endpoints so it can "figure out disputes dynamically." Before agreeing, you must compare a **fixed deterministic workflow** against a **tool-selecting agent** on predictability, call count, cost, and safety.

## Prerequisites & Glossary
- [Module 04](../../04-foundation-models-to-production/README.md) and [ReAct / HITL in GLOSSARY.md](../../../GLOSSARY.md).

## Fixed Workflow vs. Tool-Selecting Agent

| Dimension | Fixed Deterministic Workflow | Bounded State-Graph Agent (Chosen) | Unconstrained Autonomous Agent |
|---|---|---|---|
| **Predictability** | Highest (identical path every run) | High (explicit state transitions & step cap) | Low (model chooses arbitrary loops) |
| **Tool / LLM Calls** | 1–2 calls | 2–3 bounded calls (max 5 iterations) | Unbounded without hard caps |
| **Recovery on Tool Failure** | Simple retry / fail-fast | Checkpointed resume from last completed node | Hard to replay safely |
| **Auditability** | Complete | Complete (typed trace per transition) | Opaque reasoning chains |

### Which Steps Must Remain Deterministic?
1. **Effective-date policy filtering (`as_of`)** — never let an agent "decide" whether v1 or v2 applies.
2. **Transaction state & minor-unit math** (`pending` vs. `settled`, `125000` → `INR 1,250.00`).
3. **Human approval verification & idempotent CRM write** — enforced in application code, never by a prompt instruction.

## Independent Exercise
Compare the `non_agent_baseline` and `controlled_agent` rows in [`deliverables/workflow-evaluation.csv`](../deliverables/workflow-evaluation.csv). Under what condition would you keep the simpler non-agent baseline in production?
