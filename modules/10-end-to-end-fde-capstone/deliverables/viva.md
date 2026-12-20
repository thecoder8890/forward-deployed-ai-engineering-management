# Capstone Viva — 15 Executive & Technical Defense Q&As

1. **Q (CFO): Why should we trust a 50% cash realization rate instead of assuming 0% cash savings?**
   **A:** Because we do not claim layoffs; 50% reflects measurable overtime avoidance and deferred hiring across 120 analysts, and we gate full scaling on Week 10 telemetry proving net time savings ≥ 4.0 min/case.
2. **Q (CFO): What happens if adoption stalls at 45% and time saved is only 3 minutes?**
   **A:** Our `Conservative` model shows `-45.36%` 18-month ROI with no payback. That is why Gate 5 (Week 10) is an explicit stop-loss—if pilot metrics fall below 4.0 min or 50% trajectory, we pause before committing Year-1 OpEx.
3. **Q (CRO): Your citation correctness is 94.44%, not 100%. Why is that acceptable?**
   **A:** The single miss (`EVAL-11`) is an ambiguous multi-policy query. Because the AI layer has zero write handles and every note requires a separate Senior Reviewer (`SoD`), a human verifies citations before any CRM note is saved.
4. **Q (CRO): Can an attacker embed instructions in a merchant name to force a refund?**
   **A:** No—three independent layers block it: `detect_prompt_injection()` quarantines suspicious fields, the AI layer has zero refund/write tools, and the HITL gate fails closed without an unexpired `ApprovalDecision`.
5. **Q (DPO): Are you claiming the system is DPDP and RBI compliant because your tests passed?**
   **A:** No. Automated tests verify our engineering controls (PII redaction, RBAC, audit trails) on synthetic data; formal legal compliance requires your DPO/Legal DPA sign-off (`CTL-07`) before connecting live customer PII.
6. **Q (Head of Cards): Why did you defer automated provisional credit (`CR-01`) to Phase 2?**
   **A:** Adding direct ledger mutations adds +5 weeks, requires 24+ new SME-labeled wire-fraud cases, and elevates the regulatory risk tier from advisory to financial execution—threatening Week 9 pilot delivery.
7. **Q (VP Platform): Why did you choose RAG over fine-tuning a custom bank LLM?**
   **A:** Card-dispute policies (`POL-DEMO` v1 → v2) change regularly and require section-level citations. RAG updates in minutes via versioned re-indexing with exact provenance, whereas fine-tuning is slow and cannot guarantee verbatim citations.
8. **Q (VP Platform): What happens if someone uploads a corrupted `policy_chunks.json` in production?**
   **A:** `/readyz` checks index presence and integrity, returns `503 SERVICE_NOT_READY`, blocks traffic from hitting the faulty revision, and triggers atomic rollback via `release-manifest.json` (proven in `rollback_rehearsal.py`).
9. **Q (VP Platform): Why wasn't Docker build or Terraform `apply` verified locally?**
   **A:** The local offline verification sandbox has no Docker daemon or cloud credentials. Rather than fabricating results, we verified all HTTP routing, readiness gating, and rollback in Python and logged Docker/cloud IaC as the first CI step.
10. **Q (Operations Lead): How do you prevent duplicate CRM notes if a reviewer double-clicks Approve?**
    **A:** `submit_approval()` keys every write by `approval_id` in `applied_approvals`; replaying the same `approval_id` returns `idempotent_replay: true` and writes zero duplicate notes.
11. **Q (Operations Lead): What if an analyst edits a draft after a reviewer already approved v1?**
    **A:** `revise_draft()` increments `draft_version` (1 → 2) and resets state to `AWAIT_APPROVAL`. Submitting a v1 approval against v2 fails closed with `stale_draft_version`.
12. **Q (Operations Lead): How will our internal team run this after the FDEs leave in Week 12?**
    **A:** In Week 11, client engineers must pass three reverse-shadowing drills (policy refresh, rollback rehearsal, reviewer revocation) with zero FDE intervention before exit sign-off.
13. **Q (Data Steward): How do you prove no dispute records were silently dropped during ingestion?**
    **A:** M03's `pipeline.py` outputs an exact reconciliation report (`30 input = 24 accepted + 3 duplicates + 3 quarantined invalid rows`) and verifies idempotency on re-runs.
14. **Q (ML Engineer): How do you keep LLM token costs inside the INR 30,000/month OpEx cap?**
    **A:** After INR 12k hosting and INR 8k SME maintenance, INR 10k remains for inference (`INR 1.67/case` at 6,000 adopted cases), enforced via top-3 chunk budgets, deterministic pre-filters, and tiered model routing.
15. **Q (Sponsor): What is the exact single decision you need from us today?**
    **A:** Authorize Phase 1 pilot setup (`INR 300,000`) under a Fixed-Fee Stage-Gate contract, initiate DPO review (`CTL-07`), and confirm `CR-01` deferral to Phase 2.
