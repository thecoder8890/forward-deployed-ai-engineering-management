# Module 02 Assessment (40 Points)

- **Part A — Multiple Choice:** 8 questions × 1 pt = **8 points**
- **Part B — Scenario Analysis:** 3 questions × 4 pts = **12 points**
- **Part C — Practical Task:** 1 deliverable = **20 points**

## Part A: Multiple Choice (8 Points)

1. **Q1 (1 pt):** Why is RAG preferred over fine-tuning when bank dispute policies change weekly?
   - A) RAG eliminates all latency.
   - B) Updating indexed policy documents takes minutes without retraining or re-evaluating model weights.
   - C) Fine-tuning cannot output JSON.
   - D) RAG requires no evaluation dataset.

2. **Q2 (1 pt):** Why can't an embedding vector replace a document/version identifier (`policy_id`, `version`, `effective_from`)?
   - A) Embeddings are too short.
   - B) Superseded v1 and active v2 policies share similar wording and produce nearly identical vectors, so metadata filtering is required.
   - C) Vector databases do not store strings.
   - D) Embeddings only work for English.

3. **Q3 (1 pt):** Which calculation should ALWAYS remain deterministic code rather than delegated to an LLM?
   - A) Summarizing a 3-paragraph policy exception.
   - B) Checking whether `TX-100` (`pending`) and `TX-101` (`settled`) have different posting states and formatting `amount_minor: 125000` as `INR 1,250.00`.
   - C) Drafting a polite explanation for an analyst.
   - D) Identifying the phrasing of a customer question.

4. **Q4 (1 pt):** In fine-tuning data preparation, what happens if near-duplicate cases appear in both train and test splits?
   - A) Training fails to converge.
   - B) Offline metrics are artificially inflated by memorization and fail to predict production errors.
   - C) Inference cost drops to zero.
   - D) Hallucinations become impossible.

5. **Q5 (1 pt):** What prevents a retried CRM write request from inserting duplicate case notes?
   - A) Increasing the HTTP timeout to 60 seconds.
   - B) Requiring an `X-Idempotency-Key` bound to `(approval_id, case_id, draft_version)`.
   - C) Using `GET` instead of `POST`.
   - D) Lowering LLM temperature to `0.0`.

6. **Q6 (1 pt):** What HTTP status code should the CRM return if a reviewer approves a draft whose `case_version` was modified concurrently by another analyst?
   - A) `200 OK`
   - B) `302 Found`
   - C) `409 Conflict`
   - D) `502 Bad Gateway`

7. **Q7 (1 pt):** Which functions still work when the LLM generation service is down, assuming retrieval is healthy?
   - A) Nothing works.
   - B) Deterministic transaction checks and active policy passage search still work, with a degraded-mode indicator to the analyst.
   - C) Automatic refunds.
   - D) Silent unverified note writing.

8. **Q8 (1 pt):** Why run a sensitivity test on a weighted build-vs.-buy matrix?
   - A) To guarantee the cheapest option wins.
   - B) To verify whether reasonable changes in stakeholder weights flip the architectural recommendation.
   - C) To eliminate the need for an ADR.
   - D) To replace security reviews.

## Part B: Scenario Questions (12 Points)

- **S1 (4 pts):** Trace what happens end-to-end when `CASE-0043` (missing policy) is submitted, from API ingress to analyst-visible UI response.
- **S2 (4 pts):** Meridian's CRM returns `503 Service Unavailable` during a 20-minute nightly batch window. Specify timeout, retry, fallback UX, and logging behavior.
- **S3 (4 pts):** A stakeholder demands fine-tuning on 500 tickets to fix inconsistent JSON keys. What cheaper, safer alternative should you implement first, and what conditions would justify fine-tuning later?

## Part C: Practical Task (20 Points)
Complete `ADR-001` using [labs/template-adr.md](../labs/template-adr.md), verify all three traces in `deliverables/request-sequences.md`, and run `tests/test_contract.py` to validate sample payloads against `deliverables/integration-contract.json`.
