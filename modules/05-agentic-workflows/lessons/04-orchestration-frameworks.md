# L04: Orchestration Frameworks

**Client decision:** Your team evaluates **LangChain**, **LangGraph**, **AutoGen**, and **CrewAI** for Meridian's dispute assistant. You must compare them honestly and choose an orchestration pattern that guarantees explicit state transitions, iteration caps, and deterministic offline testing.

## Prerequisites & Glossary
- Completed [L03](./03-state-and-memory.md).

## Framework Comparison on the Meridian Dispute Task

| Framework | Core Abstraction | Strengths for Enterprise FDE | Risks / Trade-Offs |
|---|---|---|---|
| **LangChain** | Composable chains & tool wrappers | Huge ecosystem of loaders/integrations; fast prototyping | Linear chains struggle with stateful human-in-the-loop pause/resume |
| **LangGraph** | Explicit directed state graph with checkpointers | **Best fit for regulated HITL:** explicit transitions, durable checkpoints, interrupt-before-write | Slightly more boilerplate than simple chains |
| **AutoGen** | Multi-agent conversational message passing | Flexible agent-to-agent debate & coding loops | Free-form multi-agent chatter is harder to bound and audit in banking |
| **CrewAI** | Role-based agent teams & tasks | Intuitive business-role modeling for demos | Higher abstraction hides low-level state/idempotency control |

## Chosen Architecture: Explicit State Graph (LangGraph Pattern, Pure-Python Local Equivalent)
For production, **LangGraph** is recommended because it models approval pause/resume as first-class graph interrupts with durable checkpoints. In this repository, `src/agent_workflow.py` implements the exact same explicit state-graph pattern (`INTAKE -> RETRIEVE -> DRAFT -> AWAIT_APPROVAL -> COMMIT_NOTE | ABSTAIN | REJECTED`) with a hard `max_steps = 5` cap and zero external credentials required.

## Independent Exercise
Trace the transitions in [`deliverables/workflow-diagram.md`](../deliverables/workflow-diagram.md) and verify which state is terminal when `CASE-0043` finds no active policy.
