# L04 — Fine-Tuning Lifecycle, Split Hygiene & Cost Gates

## Client Decision

A data scientist proposes fine-tuning an open-weights 8B model on 500 historical Meridian dispute notes to "make the tone sound more like our senior analysts." Should you approve fine-tuning in Phase 1, and what lifecycle rules apply if you ever fine-tune in Phase 2?

## Terminology & First Principles

- **Supervised Fine-Tuning (SFT) / LoRA:** Adapts a base model's output format, domain phrasing, or classification boundaries using curated `(input, ideal_output)` pairs.
- **Data Leakage & Split Hygiene:** Splitting train/validation/test randomly at the *turn* level leaks identical customers or policies across splits, inflating test accuracy artificially. Always split by **case/customer ID and time (`as_of`)**.
- **RAG-First Gate:** Never fine-tune until a prompt + RAG baseline has been measured on a held-out eval set (like M04's 24-case set) and proven to fail on *style/formatting* rather than *retrieval*.

### Fine-Tuning Decision & Lifecycle Gate

```mermaid
flowchart LR
    B["1. Measure RAG Baseline<br/>(M04 24-Case Benchmark)"] --> G1{"Is Failure Caused by<br/>Retrieval or Policy Drift?"}
    G1 -->|"Yes"| FIXRAG["Fix Chunking / Retriever<br/>(Do NOT Fine-Tune)"]
    G1 -->|"No (Consistent Format/Tone Gap)"| CUR["2. Curate Redacted Dataset<br/>(Time & Case-ID Split)"]
    CUR --> TR["3. Train LoRA Adapter<br/>(Pinned Base Model Snapshot)"]
    TR --> EV["4. Held-Out Regression Eval<br/>(Check Catastrophic Forgetting)"]
    EV -->|"Beats RAG + Clears ROI"| DEP["5. Deploy Versioned Adapter"]
    EV -->|"Regresses Abstention"| REJ["Reject & Keep RAG"]
```

## Worked Example — Cost & Risk Gate for Meridian Phase 1

- **Proposal:** Fine-tune on 500 historical dispute notes.
- **Check 1 (Data Reality):** Historical notes contain unredacted customer emails/PANs and 16.67% unsupported recommendations (`m01_tickets.csv`). Training on noisy history teaches the model to repeat past analyst mistakes!
- **Check 2 (Economics):** Dedicated GPU hosting for a custom fine-tuned adapter exceeds Meridian's `INR 10,000/mo` variable inference budget (`M08`).
- **Decision:** Reject fine-tuning in Phase 1; achieve `94.44%` citation correctness and `100%` abstention via deterministic rules + grounded RAG first.

## Where It Fails & Anti-Patterns

1. **Catastrophic Forgetting:** Fine-tuning aggressively on narrow dispute templates degrades the model's ability to follow abstention instructions on unseen cases (`CASE-0043`).
2. **Training on Unaudited Historical Tickets:** Encoding legacy policy `v1` behaviors directly into model weights.

## Hands-On Exercise

List three preconditions that would need to hold in Phase 2 before revisiting LoRA fine-tuning for Meridian Retail Bank, and verify them against [`../labs/guided-lab.md`](../labs/guided-lab.md).
