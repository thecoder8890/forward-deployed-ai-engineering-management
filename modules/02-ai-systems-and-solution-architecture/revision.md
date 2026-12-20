# Module 02 One-Page Revision & Interview Prep

## Key Decisions to Remember
1. **Deterministic code first, RAG second, fine-tuning last:** Keep state checks, currency math (`amount_minor`), and approval gates in deterministic code.
2. **Metadata beats raw vector similarity for versions:** Filter by `as_of` effective dates before ranking chunks.
3. **Design for degraded mode:** If generation fails, retrieval still helps; if CRM returns `503`, policy search still works and writes are safely disabled.
4. **Every write needs idempotency + concurrency checks:** `X-Idempotency-Key` prevents duplicate notes; `case_version` (`409 Conflict`) prevents stale approvals.

## 5 FDE Interview Questions & Concise Answers
1. **Q: Why not fine-tune an LLM on our bank's dispute policies?**  
   *A:* Policies change frequently and require exact section citations. Fine-tuning bakes stale facts into weights and cannot guarantee verifiable citations; RAG updates in minutes via re-indexing.
2. **Q: How do you prevent a RAG system from citing a superseded policy?**  
   *A:* Store `effective_from` and `effective_to` metadata on every chunk and enforce deterministic date filtering by the case `as_of` date before similarity ranking.
3. **Q: What still works if the LLM provider goes down?**  
   *A:* Deterministic transaction state checks and active policy retrieval still surface relevant sections to the analyst, with a visible degraded-mode banner.
4. **Q: How do Spring Boot, Kafka, and Python fit together in an enterprise bank?**  
   *A:* Spring Boot owns the CRM system of record and RBAC; Kafka broadcasts policy-update events; a Python FastAPI service owns retrieval, prompting, and evaluation.
5. **Q: When would you reverse a "RAG over fine-tuning" ADR?**  
   *A:* When volume is high enough (>250K/month) or strict air-gapped latency demands a small dedicated model for style/extraction—while still keeping factual policies in retrieval.
