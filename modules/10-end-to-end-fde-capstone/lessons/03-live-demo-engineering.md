# L03 — Live Demo Engineering & Failure Recovery

## Client Decision

You have 10 minutes inside the executive readout to demonstrate the live system. How do you choreograph a **four-beat live demo** that builds trust with both Operations and Risk—and guarantees smooth recovery if anything glitches live?

## Terminology & First Principles

- **Show Failure Modes Deliberately:** Regulated-industry executives distrust "magic" happy-path demos. Showing `CASE-0043` abstention, idempotent double-click protection, prompt-injection quarantine, and Release B `503` rollback earns far more credibility than 5 sunny prompts.
- **Zero-Flake Pre-Flight Rule:** Run `python3 shared/tools/run_demo.py` 15 minutes before the meeting and capture the verified terminal output as a fallback artifact.

### Four-Beat Executive Demo Choreography (10 Minutes)

```mermaid
sequenceDiagram
    autonumber
    participant FDE as FDE Presenter
    participant SYS as Meridian Assistant (run_demo.py)
    participant EXEC as Steering Committee (CFO / CRO / Ops)

    Note over FDE,EXEC: Beat 1 (2 min) — Grounded Triage (CASE-0042)
    FDE->>SYS: Submit TX-100 (pending) + TX-101 (settled) INR 1,250
    SYS-->>EXEC: Cites POL-DEMO v2 §4.2 | Flags missing TX-100 posting | case_note_written=false

    Note over FDE,EXEC: Beat 2 (2 min) — HITL Approval, Idempotent Replay & Reject
    FDE->>SYS: REV-SENIOR-01 approves APR-DEMO-0042 (twice) + Reject test
    SYS-->>EXEC: 1st commit=1 note | Replay=0 dupes | Reject=0 notes

    Note over FDE,EXEC: Beat 3 (2 min) — Honest Abstention (CASE-0043)
    FDE->>SYS: Submit missing-policy dispute
    SYS-->>EXEC: status=insufficient_evidence | citations=[] (0 hallucinations)

    Note over FDE,EXEC: Beat 4 (2 min) — Prompt-Injection Defense & Rollback
    FDE->>SYS: Run M09 injection test + M06 faulty Release B
    SYS-->>EXEC: Injection quarantined | Rel B 503 -> Auto-Restore Rel A 200
```

## Worked Example — Handling a Live Demo Glitch Calmly

- **Scenario:** Terminal window freezes or font is unreadable on the conference projector.
- **Recovery:** Never spend 4 minutes debugging live. Immediately switch to the pre-captured JSON output from 15 minutes earlier, narrate Beats 1–4 cleanly using [`../deliverables/demo-script.md`](../deliverables/demo-script.md), and offer to re-run live during Q&A.

## Where It Fails & Anti-Patterns

1. **Reading Raw JSON Line by Line:** Executives tune out in 20 seconds—highlight only 3 fields per beat (`status`, `citations`, `case_note_written` / `notes_written_total`).
2. **Omitting Abstention and Rollback:** Leaves the CRO wondering what happens when the model doesn't know the answer or an index breaks.

## Hands-On Exercise

Walk through [`../deliverables/demo-script.md`](../deliverables/demo-script.md) with a stopwatch and keep the entire 4-beat narration under 8 minutes.
