# L05 — Token & Infrastructure Unit Economics

## Client Decision

Engineering asks: *"Inside our `INR 30,000/month` recurring OpEx ceiling, what is the maximum variable LLM inference cost per adopted dispute before our ROI breaks?"*

## Terminology & First Principles

- **Fixed vs. Variable OpEx:**
  - *Fixed Monthly Floor (`INR 20,000/mo`):* Container hosting + index storage + logs (`INR 12,000`) + monthly SME eval maintenance (`INR 8,000`).
  - *Variable Inference Budget (`INR 10,000/mo`):* Remaining headroom for LLM API tokens / inference calls.
- **Unit Ceiling Formula:**
  $$\text{Max Variable Cost/Case} = \frac{\text{Variable Budget}}{\text{Adopted Cases/Month}} = \frac{\text{INR } 10,000}{6,000\text{ cases}} = \mathbf{\text{INR } 1.67/\text{case}}$$

### Per-Case Token & Routing Cost-Control Architecture

```mermaid
flowchart LR
    BUD["Monthly OpEx Cap: INR 30,000<br/>Fixed: INR 20,000 | Variable: INR 10,000<br/>Ceiling: INR 1.67 / adopted case"] --> L1["Lever 1: Deterministic Pre-Filter<br/>(Abstain CASE-0043 at 0 tokens)"]
    L1 --> L2["Lever 2: Top-3 Chunk Budget<br/>(~1,200 tokens vs. 15,000 full PDF)"]
    L2 --> L3["Lever 3: Tiered Model Routing<br/>(Fast model ~INR 0.35/req for standard;<br/>Frontier only for complex escalations)"]
    L3 --> RES["Observed Pilot Run-Rate:<br/>~INR 0.35 - 0.60 / case<br/>(64%+ Safety Margin Below Cap)"]
```

## Worked Example — Diagnosing an Agentic Token Explosion

Suppose an engineer deploys an unconstrained multi-step agent that makes **6 LLM calls per dispute** passing full policy PDFs at `INR 0.75/call` = **`INR 4.50/case`**:
- Monthly variable spend at `6,000` cases = `6,000 × 4.50 = INR 27,000/mo`.
- Total monthly OpEx jumps from `INR 30,000` → **`INR 47,000/mo`**.
- Net operating benefit collapses from `INR 30,000/mo` → `INR 13,000/mo`, stretching payback from **10 months to 23+ months** (fails Finance hurdle!).
- **Fix:** Enforce M03 section chunking + M04 top-3 retrieval + M05 bounded workflow (`max_steps = 5`, 1 drafting call).

## Where It Fails & Anti-Patterns

1. **Unbounded Context Stuffing:** Passing entire customer chat histories or 40-page PDFs on every turn.
2. **Zero FinOps Alerts:** Discovering a runaway retry loop only when the monthly cloud invoice arrives.

## Hands-On Exercise

Calculate how much monthly OpEx margin remains if Meridian scales from `10,000` to `15,000` monthly cases (`9,000` adopted at `60%`) while keeping variable inference at `INR 0.50/case` (`INR 4,500/mo` variable + `INR 20,000` fixed = `INR 24,500/mo` total!).
