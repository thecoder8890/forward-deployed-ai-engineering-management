# Module 04 Assessment (40 Points)

- **Part A — Multiple Choice:** 8 questions × 1 pt = **8 points**
- **Part B — Scenario Analysis:** 3 questions × 4 pts = **12 points**
- **Part C — Practical Task:** 1 deliverable = **20 points**

## Part A: Multiple Choice (8 Points)
1. **Q1 (1 pt):** Does setting `temperature = 0.0` guarantee zero hallucinations?
   - A) Yes, always.
   - B) No—it reduces sampling randomness, but a model can still hallucinate if context lacks evidence.
   - C) Yes, if context exceeds 100K tokens.
   - D) Only in Python.
2. **Q2 (1 pt):** For 3 questions with 2, 1, and 3 relevant chunks retrieving 1, 1, and 0 relevant chunks in top-3, what is **macro** Recall@3?
   - A) `0.3333`
   - B) `0.5000`
   - C) `0.6667`
   - D) `1.0000`
3. **Q3 (1 pt):** For the same 3 questions above, what is **pooled (micro)** Recall@3?
   - A) `2/6` (`0.3333`)
   - B) `3/6` (`0.5000`)
   - C) `1/3` macro
   - D) `0.75`
4. **Q4 (1 pt):** Why must `insufficient_evidence` (no-evidence) cases be excluded from Recall@k?
   - A) They are too hard.
   - B) Their relevant-chunk denominator is `0` (`0/0` undefined); they belong in Appropriate Abstention Rate.
   - C) Recall@k only works on JSON.
   - D) They always score 1.0.
5. **Q5 (1 pt):** Why does a valid retrieved `policy_id` in `citations` not automatically prove the draft answer is supported?
   - A) The draft text can still contradict the cited policy (e.g., declaring a confirmed duplicate when s4.2 forbids it).
   - B) JSON arrays cannot hold citations.
   - C) Document IDs expire every minute.
   - D) Embeddings are always wrong.
6. **Q6 (1 pt):** What should happen if the model's output fails JSON schema or citation verification?
   - A) Pass raw text straight into the CRM note.
   - B) Retry once with bounded fallback; if still invalid, block CRM write and show raw retrieved policy passages to the analyst.
   - C) Ignore the error.
   - D) Delete the ticket.
7. **Q7 (1 pt):** Why must you never tune retrieval thresholds or prompts directly on the 24-case held-out evaluation set?
   - A) It slows down Python.
   - B) Overfitting to the held-out set invalidates it as an unbiased measure of generalization.
   - C) Git blocks editing JSONL files.
   - D) Recall@3 becomes negative.
8. **Q8 (1 pt):** After launch, abstention rate jumps from 10% to 35% overnight while held-out benchmark scores stay at 95%. What is the most likely cause?
   - A) Input mix shift (e.g., new out-of-scope UPI/crypto queries entering the queue).
   - B) Python syntax error.
   - C) Hardware failure.
   - D) Model weight corruption.

## Part B: Scenario Questions (12 Points)
- **S1 (4 pts):** Explain how retrieval Recall@3 could rise from 85% to 98% while unsupported answers simultaneously increase.
- **S2 (4 pts):** A model benchmark shows Model A has 97% citation accuracy at 2.4s p95 / INR 1.15 per case, and Model B has 95% citation accuracy at 1.1s p95 / INR 0.35 per case. How do you choose and document the decision?
- **S3 (4 pts):** Compliance updates `POL-DEMO` v2 to v3, and analysts report stale answers 4 hours later. Walk through your drift investigation checklist.

## Part C: Practical Task (20 Points)
Run `modules/04-foundation-models-to-production/src/eval_runner.py` and `tests/test_rag.py`, verify the hand calculation of macro vs. pooled recall, and explain the root cause of the baseline vs. improved gap in `deliverables/benchmark.csv`.
