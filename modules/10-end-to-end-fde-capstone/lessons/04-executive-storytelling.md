# L04 — Executive Storytelling & Trade-Off Framing (Pyramid Principle)

## Client Decision

You have **8 slides and 12 minutes** before Meridian's CFO, CRO, Head of Cards, and VP Platform Engineering. Engineers naturally present bottom-up (*"First we wrote a CSV parser, then we built a retriever..."*) and lose the room before Slide 4. How do you structure an executive readout top-down?

## Terminology & First Principles

- **The Pyramid Principle (Barbara Minto):** Lead on **Slide 1** with the governing recommendation and exact decision ask (*"Conditional Go for INR 300,000 Phase 1 pilot"*), then support it with three balanced pillars: **Operational & Technical Proof**, **Risk & Governance Controls**, and **Auditable Economics**.
- **Action Titles:** Every slide title states the takeaway (*"Hybrid RAG + HITL Hits 94.44% Citation & 100% Abstention"*), never a vague label (*"Evaluation Results"*).
- **Trade-Off Framing:** Show what you deliberately *excluded* (`CR-01` wire fraud & auto-credit, fine-tuning in Phase 1) and why that protects the Week 9 launch and ROI.

### Top-Down Executive Pyramid Structure (8-Slide Deck)

```mermaid
flowchart TD
    TOP["Slide 1: Governing Recommendation<br/>CONDITIONAL GO — INR 300k Setup + INR 30k/mo Cap<br/>(20-Analyst Advisory Pilot + Gate 5 Stop-Loss)"]
    TOP --> P1["Pillar 1: Problem & Technical Proof<br/>Slide 2: M01 Baseline (18.42m)<br/>Slide 3: M02 RAG vs. Fine-Tune<br/>Slide 4-5: Live Demo + 94.44% Eval + Rollback"]
    TOP --> P2["Pillar 2: Risk & Governance<br/>Slide 6: M09 PII, Injection, SoD<br/>+ Honest CTL-07 DPO Boundary"]
    TOP --> P3["Pillar 3: Economics & Plan<br/>Slide 7: M08 M10/M12 Payback (28.57%/21.43%)<br/>Slide 8: M07 12-Week Gates & Named Sign-Offs"]
```

## Worked Example — Rewriting a Weak Slide Title

- **Weak (Bottom-Up):** *"Module 08 Financial Model Overview"*
- **Strong (Action Title):** *"Pilot Pays Back in Month 10–12 (21.43%–28.57% ROI) with Conservative 50% Cash Realization & Week 10 Stop-Loss"*
- **Why It Works:** Even if the CFO glances up for 3 seconds, the core claim, key assumption, and downside protection are unmistakable.

## Where It Fails & Anti-Patterns

1. **Burying the Decision Ask on Slide 18:** Executives interrupt on Slide 2 asking *"What do you actually want us to approve today?"*
2. **Dumping Code or Raw Logs onto Executive Slides:** Keep Python code in Git and `run_demo.py`; put clear metrics, trade-offs, and sign-off owners on slides.

## Hands-On Exercise

Inspect [`../deliverables/pitch-outline.md`](../deliverables/pitch-outline.md) and [`../deliverables/executive-summary.md`](../deliverables/executive-summary.md) and confirm every slide maps cleanly to one executive question.
