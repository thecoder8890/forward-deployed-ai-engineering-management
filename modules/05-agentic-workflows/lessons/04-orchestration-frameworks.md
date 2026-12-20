# L04 — Orchestration Frameworks: Plain Python vs. LangGraph, LangChain, AutoGen & CrewAI

## Client Decision

Your team must decide whether to build the Meridian dispute workflow in **plain Python stdlib (`src/agent_workflow.py`)**, **LangGraph**, **LangChain**, **AutoGen**, or **CrewAI**. When does an orchestration framework help, and when does it add unnecessary abstraction and dependency risk?

## Terminology & First Principles

Frameworks are **implementation vehicles**, not architectural guarantees. Whether you use LangGraph or pure Python dataclasses, the *same* invariants must hold: explicit state graph, bounded steps, typed tool contracts, durable checkpointing, and fail-closed HITL gates.

### Orchestration Framework Selection Guide

```mermaid
flowchart TD
    Q1{"Need multi-step pause/resume,<br/>durable checkpoints & HITL?"}
    Q1 -->|"No (Single RAG call)"| P1["Plain Python / Direct SDK<br/>(Lowest dependency & latency)"]
    Q1 -->|"Yes"| Q2{"Regulated deterministic graph<br/>(Banking / Healthcare)?"}
    Q2 -->|"Yes"| P2["Plain Python State Machine (M05)<br/>or LangGraph (Production Scale)"]
    Q2 -->|"No (Open-ended multi-persona research)"| P3["AutoGen / CrewAI<br/>(Experimental / Non-transactional)"]
```

## Framework Comparison Matrix

| Framework | Mental Model | Production Banking Fit | Key Strength | Watch-Out |
| :--- | :--- | :---: | :--- | :--- |
| **Plain Python State Machine (`src/agent_workflow.py`)** | Explicit dataclass + methods | **High (Ideal for thin pilots & CI)** | Zero external dependencies, 100% transparent debugging | You write your own retry/checkpoint glue |
| **LangGraph** | Explicit cyclic/acyclic state graph + checkpointer | **High (Production enterprise standard)** | Native interrupt/resume for HITL, Postgres checkpointers | Version churn; keep business logic decoupled from graph wrappers |
| **LangChain (LCEL)** | Linear prompt/retriever chains | Medium | Fast prototyping of RAG pipelines | Opaque abstractions when debugging nested failures |
| **AutoGen / CrewAI** | Multi-agent role-playing conversations | Low for regulated writes | Good for offline brainstorming / multi-perspective research | Hard to bound token cost, latency, and deterministic audit trails |

## Worked Example — Mapping `src/agent_workflow.py` to LangGraph

Our stdlib `DisputeAgentWorkflow` implements the **exact LangGraph architecture**:
- `CaseRecord` = LangGraph `TypedDict` State
- `run_triage()` = `INTAKE → RETRIEVE → DRAFT → interrupt(AWAIT_APPROVAL)`
- `CaseStateStore(checkpoint_path)` = LangGraph `SqliteSaver` / `PostgresSaver`
- `submit_approval()` = Resume from interrupt after human decision

Because business logic lives in plain Python functions, migrating to LangGraph later takes < 50 lines of adapter code.

## Where It Fails & Anti-Patterns

1. **Multi-Agent "Role-Play" for Simple Banking Triage:** Spawning 4 agents ("Intake Agent", "Policy Agent", "Critique Agent", "Manager Agent") turns a 1-second lookup into 12 LLM calls and triples hallucination surface area.
2. **Framework Lock-In:** Burying policy-version rules inside opaque framework callbacks so unit tests cannot run without mocking 15 library internals.

## Hands-On Exercise

Inspect [`../src/agent_workflow.py`](../src/agent_workflow.py) and verify how `DisputeAgentWorkflow` separates pure retrieval (`rag_pipeline.py`) from state transitions and persistence (`CaseStateStore`).
