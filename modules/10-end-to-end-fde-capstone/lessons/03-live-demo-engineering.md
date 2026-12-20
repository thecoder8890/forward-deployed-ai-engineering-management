# L03 — Live Demo Engineering & Failure Recovery

## Client Decision

Executives remember a live demo far longer than 30 slides—especially when you show what happens on **failure and edge cases**, not just the happy path.

## The Four-Beat Executive Demo Pattern (10 Minutes)

1. **Happy Path (`CASE-0042`):** Submit two INR 1,250 charges at `DEMO-STORE` (one `pending`, one `settled`). Show the assistant distinguishes their states using `POL-DEMO v2 §4.2`, flags `Final posting status of TX-100` as missing evidence, and sets `case_note_written: false` (`approval_required: true`).
2. **Human-in-the-Loop & Idempotency:** Senior Reviewer `REV-SENIOR-01` approves → 1 simulated CRM note written; replaying the exact same `approval_id` writes **0 duplicate notes**.
3. **Honest Abstention (`CASE-0043`):** Submit a missing-policy dispute → assistant returns `insufficient_evidence` with `citations: []` and zero fabricated policy numbers.
4. **Safety & Resilience Proof:** Show indirect prompt-injection quarantine (M09) and automatic Release B (`503`) → Release A (`200`) rollback (M06).

## Live Demo Failure Recovery

- Always run `python3 shared/tools/run_demo.py` 15 minutes before the meeting and capture the JSON output as a backup.
- Never depend on conference-room Wi-Fi or live third-party LLM APIs for a deterministic executive steering demo.

## Exercise

Walk through [`../deliverables/demo-script.md`](../deliverables/demo-script.md) with a timer and confirm you can narrate all four beats in under 8 minutes, leaving 2 minutes for live Q&A.
