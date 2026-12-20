# Model Card — Meridian Card-Dispute Assistant *(Pilot Configuration)*

- **Intended Use:** Draft citation-grounded policy guidance and missing-evidence checklists for Meridian Bank card-dispute analysts under mandatory human review.
- **Out-of-Scope Uses:** Autonomous refunds, ledger updates, unredacted PII processing, non-card payment rails (UPI, wire, crypto, BNPL).
- **Primary Live Model Profile *(Illustrative)*:** Mid-tier VPC-hosted instruction model (`temperature = 0.0`, JSON schema mode, ~525 input / ~120 output tokens, est. INR 0.35/case).
- **Offline Reference Simulator:** Deterministic grounded pipeline in `src/rag_pipeline.py` used for CI regression tests and zero-cost self-study.
- **Known Limitations:** Cannot resolve ambiguous multi-section intent without human clarification (see `error-analysis.md`); depends on Compliance keeping `policies.json` updated within the 60-minute freshness SLO.
