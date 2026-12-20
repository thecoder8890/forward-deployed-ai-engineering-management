# L02 — End-to-End Integration Architecture (`shared/tools/run_demo.py`)

## Client Decision

Meridian's VP of Platform Engineering asks: *"Prove with one single deterministic command from the repository root that data ingestion, grounded RAG, HITL approval, rollback readiness, ROI economics, and security controls all agree on `CASE-0042` and `CASE-0043` without hidden mocks or live network dependencies."*

## Terminology & First Principles

- **Contract Drift:** The #1 failure mode in multi-module systems—e.g., M03 emits `amount_minor` as integers while M04 expects float rupees, or M05 changes `draft_version` without M06 updating its approval payload.
- **Single-Command Integration Harness (`shared/tools/run_demo.py`):** Imports and executes the real production modules from M03, M04, M05, M06, M08, and M09 in sequence inside one Python stdlib script, exiting `0` only if every stage passes.

*Java / Spring Boot Parallel:* Direct equivalent of a full-stack `@SpringBootTest` integration suite running against embedded fixtures before cutting a release candidate.

### Six-Stage Unified Integration Pipeline (`shared/tools/run_demo.py`)

```mermaid
flowchart LR
    S1["1. M03 Data Pipeline<br/>30=24+3+3 | 0 PII | 6 chunks"] --> S2["2. M04 RAG & 24-Case Eval<br/>CASE-0042 v2 §4.2 | CASE-0043 abstain<br/>94.44% cite | 100% abstain"]
    S2 --> S3["3. M05 HITL Workflow<br/>Approve=1 note | Replay=0 dupes<br/>Reject=0 notes"]
    S3 --> S4["4. M06 Rollback Rehearsal<br/>Rel A 200 -> Rel B 503 -> Rel A 200"]
    S4 --> S5["5. M08 ROI Calculator<br/>M10 Payback (28.57%)<br/>M12 Ramp (21.43%)"]
    S5 --> S6["6. M09 Security Controls<br/>PII Scrub + Injection Quarantine<br/>+ SoD Block"]
```

## Worked Example — Interpreting `run_demo.py` Output

Running `python3 shared/tools/run_demo.py` returns structured JSON with `"overall_passed": true`:
- `M03_data_pipeline`: `"reconciliation": "30=24+3+3"`, `"chunks": 6`
- `M04_rag_and_eval`: `"case_0042_status": "needs_review"`, `"case_0043_status": "insufficient_evidence"`, `"improved_citation_correctness": 0.9444`, `"improved_abstention": 1.0`
- `M05_hitl_workflow`: `"notes_after_approve_and_replay": 1`, `"reject_reason": "rejected_by_reviewer"`
- `M06_rollback_rehearsal`: `"rollback_triggered": true`
- `M08_economics`: `"steady_payback_month": 10`, `"steady_roi_pct": 28.57`, `"ramp_payback_month": 12`, `"ramp_roi_pct": 21.43`
- `M09_security_controls`: `"injection_action": "quarantine_for_manual_review"`, `"sod_block": "separation_of_duties_violation"`

## Where It Fails & Anti-Patterns

1. **Testing Modules Only in Isolation:** Each module's unit tests pass while the cross-module API signatures (`events_csv`, `write_outputs`) drift apart.
2. **Demoing Against Fragile External APIs:** A conference-room Wi-Fi hiccup or rate-limit `429` ruins an executive steering demo when no deterministic offline runner exists.

## Hands-On Exercise

Run `python3 shared/tools/run_demo.py` and `python3 shared/tools/validate_repo.py` from the repository root and confirm both exit `0`.
