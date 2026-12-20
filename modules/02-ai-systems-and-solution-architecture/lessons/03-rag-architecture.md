# L03: RAG Architecture

**Client decision:** Your engineering lead asks for a clear separation between the offline policy ingestion job and the online analyst query service—and wants to know how the system prevents citing a superseded policy or fabricating a citation.

## Prerequisites & Glossary
- Completed [L02](./02-where-ai-helps.md).

## Dual-Path RAG Architecture (Ingestion vs. Query)

Think of **Ingestion** as your nightly/event-driven ETL pipeline (like a Spring Batch or Kafka consumer populating Elasticsearch) and **Query** as your synchronous REST endpoint serving analysts.

```mermaid
flowchart TB
  subgraph Ingestion["Offline Ingestion Path"]
    P[Policy Store] --> PARSE[Parse & Section Split]
    PARSE --> META["Attach Metadata (policy_id, version, effective_from)"]
    META --> IDX[(Search / Vector Index)]
  end
  subgraph Query["Online Query Path"]
    Q[Analyst Case + Question] --> FILT["Filter by as_of effective date"]
    FILT --> RET[Retrieve Top-K Passages]
    IDX --> RET
    RET --> GATE{Evidence Found?}
    GATE -- No --> ABS["Abstain: insufficient_evidence"]
    GATE -- Yes --> GEN[Assemble Context & Generate Draft]
    GEN --> VER[Citation & Schema Verifier]
    VER --> OUT[Typed Draft for Human Review]
  end
```

*Text description:* Ingestion parses policies into section chunks with version and effective-date metadata and writes to the index. Query filters by `as_of`, retrieves top-k passages, abstains if evidence is missing, otherwise generates a draft and runs citation/schema verification before showing the draft to a human reviewer.

## Why an Embedding Is NOT a Document Identifier
An **embedding** is a dense numeric vector representing semantic similarity (e.g., `[0.12, -0.84, ...]`). Two different versions of `POL-DEMO` (v1 from 2024 and v2 from 2026) have *nearly identical embeddings* because they share 90% of the same words! Therefore:
- Never rely on vector similarity alone to pick the active policy.
- Always store explicit structured metadata (`policy_id`, `version`, `effective_from`, `effective_to`, `section`) and filter deterministically by `as_of` *before* ranking.

## Worked Trace: `CASE-0042` vs. `CASE-0043`
- **`CASE-0042` (`as_of: 2026-03-15`):** Date filter excludes `POL-DEMO` v1 (`effective_to: 2025-12-31`). Retriever returns `POL-DEMO` v2 s4.2. Verifier confirms every cited `(policy_id, version, section)` exists in retrieved context → emits `status: "needs_review"`.
- **`CASE-0043` (crypto wallet funding):** Retrieval returns zero passages above threshold → Abstention gate triggers *before* generation → returns `status: "insufficient_evidence"`, `citations: []`.

## Where This Fails & How to Detect It
- **Failure mode:** Omitting the citation verifier—so the LLM invents `POL-DEMO` v2 section `9.9` (which does not exist).
- **Detection signal:** Citation verifier catches any `(policy_id, version, section)` not present in the retrieved chunk IDs and blocks output.

## Independent Exercise
Trace what happens in the diagram above if the **generation service times out**, while the **retrieval index is still healthy**. Which functions still work, and how should the UI notify the analyst? Compare with [deliverables/component-design.md](../deliverables/component-design.md).
