# L01: Foundation Models

**Client decision:** A stakeholder asks: *"Why not stuff the entire 200-page Meridian Bank policy manual into a 1M-token context window at temperature `0.0` so we never need retrieval or evaluation?"* You must explain how tokens, attention dilution, and sampling actually behave.

## Prerequisites & Glossary
- [Module 03 L06](../../03-data-layer-engineering/lessons/06-embeddings-and-retrieval.md).

## First-Principles Mechanics (Java/Backend Analogy)
- **Tokens:** Subword units (~0.75 English words per token). Pricing and latency scale with **input tokens + output tokens**.
- **Context Window:** Maximum tokens in one call (system prompt + retrieved evidence + user question + generated response).
- **Sampling & Temperature:** Controls randomness of next-token selection. Even at `temperature = 0.0`, floating-point batching in GPU inference is not strictly bit-identical across runs—and `temperature = 0.0` **does not prevent hallucination** if the prompt lacks grounded evidence.
- **Limits of Long Context:** Stuffing 200 pages into every request increases latency, multiplies per-request token cost by 50–100×, and degrades recall on buried exceptions ("lost in the middle").

## Worked Token Budget Trace (`CASE-0042`)
- System instructions + JSON schema: ~320 tokens
- Retrieved `POL-DEMO` v2 s4.2 chunk: ~95 tokens
- Redacted `CASE-0042` payload + question: ~110 tokens
- Generated structured JSON draft: ~120 tokens
- **Total per request:** ~525 input + ~120 output tokens (~645 tokens total vs. ~120,000 tokens if stuffing the whole manual).

## Independent Exercise
Calculate the cost multiplier if a team stuffs 100,000 input tokens into every request instead of retrieving 500 input tokens of targeted policy chunks. Verify against [deliverables/model-card.md](../deliverables/model-card.md).
