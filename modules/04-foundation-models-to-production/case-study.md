# Case Study: Diagnosing Retrieval vs. Generation Errors in Production RAG *(Fictional)*

- **Scenario:** Meridian Bank's initial lexical prototype achieved `88.9%` recall@3 yet failed `38.9%` of answerable citations (`61.1%` correctness) and `100%` of abstention checks (`0/6`).
- **Root Cause:** Without `as_of` effective-date filtering, `POL-DEMO` v1 (2024) competed directly with v2 (2026); without a relevance cutoff, out-of-scope crypto/UPI questions retrieved irrelevant card sections.
- **Intervention:** Adding deterministic `as_of` filtering, section-aware boosting, and a calibrated abstention gate lifted measured recall@3 to `100%`, citation correctness to `94.4%`, and appropriate abstention to `100%`—with zero model retraining.
