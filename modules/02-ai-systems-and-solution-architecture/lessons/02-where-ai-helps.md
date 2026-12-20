# L02 — Where AI Helps: Rules vs. Search vs. RAG vs. Fine-Tuning

## Client Decision

Meridian's Lead Architect challenges your proposal: *"Why use RAG at all? Could we solve card disputes with deterministic Java `if/else` rules, plain Elasticsearch keyword search, or a fine-tuned bank LLM?"*

## Terminology & First Principles

Never default to an LLM when a simpler deterministic mechanism suffices. Evaluate all four patterns against **policy churn frequency**, **citation auditability**, and **deterministic state logic**:

1. **Deterministic Rules:** Exact boolean/math checks (`amount_minor >= 0`, `TX-100.state == "pending"`, `effective_from <= as_of`). Zero hallucination, 100% deterministic.
2. **Keyword / Lexical Search (BM25 / Elasticsearch):** Fast document lookup, but returns raw snippets without synthesizing missing-evidence checklists or structured drafts.
3. **Retrieval-Augmented Generation (RAG):** Retrieves versioned policy chunks at query time and synthesizes a grounded, section-cited draft. Updates in minutes when `POL-DEMO v2` replaces `v1`.
4. **Fine-Tuning (SFT / LoRA):** Bakes style, tone, or narrow classification patterns into model weights. Poor fit for frequently changing bank policies because retraining is slow and weights cannot guarantee verbatim section citations.

### Architectural Pattern Selection Tree

```mermaid
flowchart TD
    Q1{"Is logic purely deterministic<br/>(math, enum, date range)?"}
    Q1 -->|"Yes"| R["Use Deterministic Code / Rules<br/>(Python/Java validation & state filter)"]
    Q1 -->|"No (Free-text policy + synthesis)"| Q2{"Do source policies change<br/>frequently or require exact citations?"}
    Q2 -->|"Yes (e.g., POL-DEMO v1 -> v2)"| RAG["Use Hybrid Rules + RAG<br/>(Selected in ADR-001)"]
    Q2 -->|"No (Stable domain style/format)"| FT["Consider Fine-Tuning<br/>(Only after RAG baseline proves gap)"]
```

## Decision Matrix Against Meridian Constraints

| Criterion | Pure Rules | Plain Search | Hybrid Rules + RAG (Selected) | Fine-Tuned LLM |
| :--- | :---: | :---: | :---: | :---: |
| **Policy Update Speed (`v1 → v2`)** | Code deploy | Instant re-index | **Minutes (versioned index)** | Days/weeks (retrain + re-eval) |
| **Verbatim Section Citation** | Manual strings | Snippet only | **Exact `policy_id/v/section`** | Unreliable (weight memorization) |
| **Handles Unseen Policy (`CASE-0043`)** | Hardcoded | Empty hits | **Fail-closed abstention** | High hallucination risk |
| **Synthesizes Missing Evidence** | Rigid | No | **Structured JSON checklist** | Possible, but drift-prone |

## Worked Example — Policy Change Sensitivity

- **Scenario:** Meridian updates `POL-DEMO` from `v1` to `v2` on `2026-01-01` changing the pending-authorization rule in `§4.2`.
- **With Fine-Tuning:** You must curate new training pairs, retrain weights, re-run full regression benchmarks, and risk the model still recalling `v1` text from pretraining/earlier weights.
- **With Hybrid Rules + RAG:** M03 re-indexes `policies.json` in < 1 second, deterministic filtering excludes `v1` for `as_of >= 2026-01-01`, and `CASE-0042` immediately cites `POL-DEMO v2 §4.2`.

## Where It Fails & Anti-Patterns

1. **Using an LLM for Arithmetic or Date Comparisons:** Never ask an LLM to subtract timestamps or convert paise to INR—compute it deterministically and pass the verified fields into the prompt.
2. **Fine-Tuning as a Knowledge Database:** Fine-tuning teaches *form and behavior*, not dynamic enterprise facts.

## Hands-On Exercise

Compare your reasoning against [`../deliverables/option-matrix.csv`](../deliverables/option-matrix.csv) and [`../deliverables/adr-001.md`](../deliverables/adr-001.md).
