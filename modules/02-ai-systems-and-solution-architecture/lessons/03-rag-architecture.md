# L03 — RAG Architecture: Dual-Path Ingestion & Query Design

## Client Decision

Engineering asks how to structure the RAG system so policy updates never disrupt live analysts and every generated answer can be audited back to a specific document version and byte hash.

## Terminology & First Principles

A production RAG architecture is **not** one script—it is **two decoupled pipelines** sharing a versioned, immutable index:

1. **Offline Ingestion Path (Write/Build Time — M03):** Reads raw policies, validates schema, retains historical versions (`v1` and `v2`), chunks by logical section boundary, computes SHA-256 content hashes, and publishes an immutable `policy_chunks.json` / vector index snapshot.
2. **Online Query Path (Read/Serve Time — M04/M06):** Accepts a redacted case (`CASE-0042`), filters chunks by `effective_from <= as_of`, retrieves top-$k$ passages, verifies score threshold (abstaining if below floor), generates a schema-validated JSON draft, and hands it to the HITL approval gate.

*Java / Spring Boot Parallel:* Identical to **CQRS (Command Query Responsibility Segregation)**—an offline batch/Kafka indexer builds a read-optimized materialized view, while the low-latency REST service queries that immutable view with zero write contention.

### Dual-Path RAG Component Architecture

```mermaid
flowchart TB
    subgraph OFF["Offline Ingestion Path (Batch / Event-Driven)"]
        P1["Raw Policies<br/>(shared/data/policies.json)"] --> P2["Validate & Retain v1/v2<br/>(M03 pipeline.py)"]
        P2 --> P3["Section Chunker + SHA-256 Lineage"]
        P3 --> IDX[("Versioned Policy Index<br/>(policy_chunks.json)")]
    end
    subgraph ON["Online Query Path (Low-Latency Synchronous HTTP)"]
        Q1["Analyst Request<br/>(CASE-0042 + as_of)"] --> Q2["PII Redact & Injection Screen"]
        Q2 --> Q3["Metadata Filter (as_of)<br/>+ Top-k Retrieval"]
        IDX --> Q3
        Q3 --> Q4{"Score >= Threshold?"}
        Q4 -->|"No (CASE-0043)"| AB["Abstain: insufficient_evidence<br/>citations = []"]
        Q4 -->|"Yes (CASE-0042)"| GEN["Grounded Draft + Citations<br/>+ JSON Schema Validation"]
        GEN --> HITL["HITL Approval Gate<br/>(approval_required: true)"]
    end
```

## Worked Example — Tracing `CASE-0042` vs. `CASE-0043`

- **`CASE-0042` (`as_of: 2026-03-15`):**
  1. Metadata filter keeps `POL-DEMO v2` (`effective_from: 2026-01-01`) and excludes superseded `v1`.
  2. Top-1 chunk matches `POL-DEMO v2 §4.2` (*Pending vs. Settled Duplicate Charges*).
  3. Output draft cites `POL-DEMO v2 §4.2`, lists `Final posting status of TX-100` as missing evidence, and waits for human approval.
- **`CASE-0043` (Missing Policy):**
  1. Retrieval scores fall below the grounding threshold.
  2. Router bypasses generation and immediately emits `status: "insufficient_evidence"`, `citations: []`, `case_note_written: false`.

## Where It Fails & Anti-Patterns

1. **Overwriting Old Policy Versions in Place:** Deleting `v1` breaks retroactive audit lookups for disputes dated before `2026-01-01`.
2. **Naive Fixed-Length Chunking:** Splitting a policy mid-paragraph separates an `"Exception:"` clause from its parent rule (quantified in Module 03's `chunk-comparison.csv`).

## Hands-On Exercise

Open [`../deliverables/component-design.md`](../deliverables/component-design.md) and identify every trust boundary crossing between the Analyst UI, the RAG Retriever, and the CRM Write Adapter.
