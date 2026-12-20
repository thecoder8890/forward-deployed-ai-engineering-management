# L04: Fine-Tuning Lifecycle

**Client decision:** A data scientist on the client team suggests fine-tuning an open-weight 8B model on 5,000 historical dispute notes instead of using a hosted foundation model with RAG. You must walk through the fine-tuning lifecycle, catch data-leakage risks, and make a cost-aware decision.

## Prerequisites & Glossary
- Completed [L03](./03-rag-architecture.md).

## End-to-End Fine-Tuning Lifecycle
1. **Example Preparation & Rights Review:** Verify legal right to train on customer dispute notes; strip all PII (PAN, email, phone).
2. **Leak-Free Train / Validation / Test Split:** Group by `case_id` and `customer_id` (and deduplicate near-duplicate templates) so the same case or merchant template never appears in both train and test.
3. **Model Adaptation:** Supervised Fine-Tuning (SFT / LoRA) on curated `(context, structured_json)` pairs.
4. **Offline Evaluation:** Measure schema validity, citation grounding, and abstention against the held-out test set.
5. **Release & Rollback:** Version weights alongside prompt and index versions; maintain rollback to the prior adapter.

### Why Near-Duplicate Cases Must Stay in One Split
Suppose `CASE-0042` ("two INR 1,250.00 entries at DEMO-STORE, one pending, one settled") is in the training set and a nearly identical ticket ("two INR 1,250.00 entries at DEMO-STORE, one pending, one settled, 1 hour later") is in the test set. The model memorizes the answer and scores 99% offline—then fails on unseen merchants or policy exceptions in production.

## Worked Cost-Aware Decision Example *(Illustrative)*
- **Option A — Prompted RAG on hosted model:** Zero GPU training cost; ~INR 0.45 per case at 10,000 cases/month = **INR 4,500/month**; policy updates take 1 minute.
- **Option B — Fine-tuned 8B model hosted on dedicated GPU:** Data curation + rights review (120 eng hours) + dedicated GPU hosting (~INR 65,000/month minimum for HA pair) + re-evaluation on every base-model upgrade.
- **Decision:** **Do not fine-tune for Phase 1.** At 10,000 cases/month, RAG + JSON schema validation is 14× cheaper to operate and handles weekly policy changes cleanly. Revisit fine-tuning only if volume exceeds ~250,000 cases/month or strict air-gapped latency requires a specialized small model.

## Independent Exercise
You have 400 labeled dispute tickets from 120 customers. Write the exact 2-step splitting rule to prevent both **customer leakage** and **temporal policy leakage** (training on 2026 rules while testing on 2025 rules). Check [assessment/solutions.md](../assessment/solutions.md).
