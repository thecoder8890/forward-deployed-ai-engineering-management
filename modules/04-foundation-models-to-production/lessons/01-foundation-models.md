# L01 — Foundation Models, Tokens, Context Windows & Structured Outputs

## Client Decision

Meridian's analysts ask why the same foundation model occasionally gives slightly different phrasing or exceeds latency/cost budgets when fed a 40-page PDF. Before picking a model, you must understand **tokenization, context windows, temperature, and schema-enforced structured outputs**.

## Terminology & First Principles

- **Token:** Sub-word unit (~0.75 English words). Both input prompt + retrieved chunks + generated output consume tokens and directly drive latency and INR cost.
- **Context Window:** Maximum tokens a model can attend to in one call. Stuffing 100k tokens degrades accuracy ("lost in the middle") and multiplies inference latency/cost compared to passing top-3 focused chunks (~600 tokens).
- **Temperature (`T`):** Controls sampling randomness. Set `T = 0.0` (or near zero) for regulated policy-citation tasks to maximize determinism.
- **Structured Output (JSON Schema):** Forces the model to emit typed fields (`status`, `citations`, `missing_evidence`, `approval_required`) so downstream Python/Java services parse it deterministically instead of scraping fragile prose.

*Java / Spring Boot Parallel:* Treat a foundation model call like calling a non-deterministic external microservice: always enforce a strict Jackson/Pydantic response DTO (`@Valid`), set `temperature=0`, and validate citations in application code before returning `200 OK`.

### Token Budget & Schema-Validated Inference Pipeline

```mermaid
flowchart LR
    SYS["System Policy Prompt<br/>(~200 tokens)"] --> CTX["Prompt Assembly<br/>(Total <= 1,200 tokens)"]
    CH["Top-3 Active Chunks<br/>(~600 tokens)"] --> CTX
    CASE["Redacted CASE-0042<br/>(~200 tokens)"] --> CTX
    CTX --> LLM["Model / Deterministic Drafter<br/>(temperature = 0.0)"]
    LLM --> VAL{"JSON Schema &<br/>Citation Validator"}
    VAL -->|"Valid & Cited"| OUT["Typed Draft DTO<br/>(needs_review, approval_required=true)"]
    VAL -->|"Malformed / Uncited"| FALL["Fail-Closed Abstention<br/>(insufficient_evidence)"]
```

## Worked Example — Token & Cost Budget for `CASE-0042`

- **Input:** System prompt (`200` tokens) + 3 section chunks (`600` tokens) + redacted `CASE-0042` (`200` tokens) = `1,000` input tokens.
- **Output:** Typed JSON draft (`200` output tokens).
- **Interpretation:** Keeping each call around `1,200` total tokens keeps per-case cloud inference around `INR 0.35/req` (`deliverables/benchmark.csv`), well below Module 08's `INR 1.67/case` variable cost ceiling.

## Where It Fails & Anti-Patterns

1. **Stuffing Entire Policy PDFs into Context:** Increases token cost 15× and lets superseded sections distract the model.
2. **Trusting Free-Text Prose Without Schema Validation:** Downstream CRM integrations break the moment the model wraps JSON in conversational text.

## Hands-On Exercise

Inspect [`../deliverables/model-card.md`](../deliverables/model-card.md) and trace how `src/rag_pipeline.py` guarantees deterministic JSON fields on `CASE-0042` and `CASE-0043`.
