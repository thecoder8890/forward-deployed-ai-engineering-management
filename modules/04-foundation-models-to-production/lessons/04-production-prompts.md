# L04: Production Prompts

**Client decision:** An unversioned prompt change breaks downstream JSON parsing in the reviewer UI, and an uncited model draft almost slips into the CRM. You must treat prompts like production code—versioned, schema-validated, and fail-closed.

## Prerequisites & Glossary
- Completed [L03](./03-retrieval-and-ranking.md).

## Versioned Prompt + Strict Output Contract
Every production prompt is tracked in [`deliverables/prompt-history.md`](../deliverables/prompt-history.md) with a semantic version (`prompt-v1.1.0`) and paired with a deterministic output validator:
1. Required fields: `case_id`, `status`, `summary`, `citations`, `missing_evidence`, `approval_required`, `case_note_written`.
2. **Citation Grounding Check:** Every `(policy_id, version, section)` in `citations` MUST exist in the retrieved chunk list for that request. Any hallucinated citation triggers rejection.
3. **Forbidden Conclusion Check:** When `transactions` contain both `pending` and `settled` states, the validator blocks any draft claiming `"confirmed duplicate"` or `"issue refund"`.
4. **Fail-Closed Handling:** If validation fails after 1 bounded retry, never forward raw text to the CRM—return a safe fallback (`status: "needs_review"`, `error: "draft_validation_failed"`) with the raw retrieved policy passages attached.

## Independent Exercise
Inspect `validate_and_ground_output()` in `modules/04-foundation-models-to-production/src/rag_pipeline.py` and trace what happens if a simulated model tries to cite `POL-DEMO` v2 section `9.9`.
