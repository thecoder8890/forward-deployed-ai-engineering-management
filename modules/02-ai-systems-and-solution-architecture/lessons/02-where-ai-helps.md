# L02: Decide Where AI Helps

**Client decision:** Meridian's CTO challenges your proposal: *"Why do we need RAG at all? Couldn't we write `if/else` rules in Java, use Elasticsearch keyword search, or fine-tune a small model on last year's tickets?"* You must justify the exact boundary between deterministic code, retrieval, and generation.

## Prerequisites & Glossary
- Completed [L01](./01-requirements-to-design.md).

## Comparing Four Approaches Against Meridian's Constraints

| Criterion | Deterministic Rules | Keyword Search | RAG (Retrieval + Generation) | Fine-Tuning Only |
|---|---|---|---|---|
| **Weekly policy updates** | Code deploy every week | Instant re-index | **Instant re-index (no retrain)** | Must retrain & re-eval every week |
| **Exact state check (`pending` vs `settled`)** | **100% reliable** | N/A | Good if paired with deterministic pre-checks | Can hallucinate states |
| **Multi-section exception synthesis** | Brittle combinatorial rules | Analyst reads raw docs | **Synthesizes + cites exact section** | Cannot cite reliably; stale knowledge |
| **Abstention when policy absent** | Easy for known enums | Empty search result | **High if gated on retrieval score** | Prone to confident fabrication |
| **Consistent JSON tone/format** | Exact | N/A | High with schema validation | **Strongest for style/format** |

## Worked Example: Weekly Policy Changes vs. Inconsistent Formatting
- **Scenario A (Policy changes weekly):** `POL-DEMO` updates from v1 (2024 provisional chargeback) to v2 (2026 hold pending entries). Under **RAG**, re-indexing the updated policy takes seconds and immediately cites v2. Under **fine-tuning**, the old v1 rule stays baked into model weights until you re-curate data and retrain.
- **Scenario B (Answer formatting is inconsistent):** Suppose retrieval already finds `POL-DEMO` v2 s4.2, but the model's prose fluctuates wildly. Here, **structured JSON schema prompting + validation** (first) or **lightweight style fine-tuning** (second) solves formatting—never fine-tuning for factual policy storage.

## Hybrid Recommendation for Meridian Bank
Use **deterministic Python/Java logic** for transaction state comparison (`pending` vs. `settled`), minor-unit math (`125000` → `INR 1,250.00`), and approval enforcement—and use **RAG** strictly for policy retrieval, exception grounding, and draft note synthesis.

## Where This Fails & How to Detect It
- **Failure mode:** Using an LLM to sum `amount_minor` or decide if `TX-100` is pending instead of deterministic code.
- **Detection signal:** Arithmetic errors or inconsistent boolean logic in regression tests.

## Independent Exercise
For `CASE-0042`, list which 2 fields of the expected output should be computed **deterministically** and which 2 require **retrieval/synthesis**. Verify against [deliverables/adr-001.md](../deliverables/adr-001.md).
