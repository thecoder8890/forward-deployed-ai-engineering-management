# L04 — Production Prompts, Versioning & Output Validation

## Client Decision

Meridian's Compliance SME notices that an early prompt (`v1.0`) occasionally wrote *"This looks like a duplicate charge; refund the customer"* even when `TX-100` was still `pending`. How do you engineer **versioned, fail-closed production prompts** backed by deterministic output validators?

## Terminology & First Principles

- **Prompt-as-Code:** Treat every prompt template like source code—versioned (`prompt-v2.1-grounded-abstain`), diffed in Git, tied to `release-manifest.json`, and regression-tested against all 24 eval cases before merge.
- **Citation Whitelist Verification:** Never trust a model's claimed citation string blindly. Verify in Python that every emitted `(policy_id, version, section)` exists verbatim in the `retrieved_chunks` passed to that exact call—reject any invented citation (`test_rejects_hallucinated_citation`).
- **Forbidden-Conclusion Guard:** Block prohibited claims (e.g., declaring a `pending` authorization a confirmed duplicate or promising a refund).

*Java / Spring Boot Parallel:* Like keeping SQL/Flyway scripts versioned in `src/main/resources` and running Bean Validation (`@Valid`) plus business-rule invariants after deserializing an external API payload.

### Prompt Lifecycle & Deterministic Output Gate

```mermaid
flowchart LR
    V1["Prompt v1.0<br/>(Free-text, no abstain rule)<br/>Abstention: 0%"] -->|"Add JSON Schema +<br/>Abstention Floor"| V2["Prompt v2.0<br/>(Grounded + Abstain)<br/>Abstention: 100%"]
    V2 -->|"Add Pending vs. Settled<br/>Evidence Check"| V21["Prompt v2.1 (Production)<br/>Citation: 94.44% | Forbidden: 0"]
    V21 --> GATE{"Post-Generation<br/>Deterministic Validator"}
    GATE -->|"Citation in retrieved_chunks?"| OK["Emit Validated Draft"]
    GATE -->|"Invented Citation / Schema Error"| BLK["Reject & Fail Closed"]
```

## Worked Example — Rejecting a Hallucinated Citation (`tests/test_rag.py`)

- **Scenario:** A rogue model outputs `citations: [{"policy_id": "POL-FAKE", "version": 9, "section": "9.9"}]`, which was never in `retrieved_chunks`.
- **Validator Check:** Set intersection `emitted_citations ⊆ retrieved_chunk_keys` fails immediately.
- **Result:** Response is blocked from reaching the analyst (`ValueError` / fail-closed abstention), guaranteeing zero fabricated policy numbers.

## Where It Fails & Anti-Patterns

1. **Editing Prompts Live in a Web UI:** Untracked prompt edits silently break `CASE-0043` abstention with no rollback trail.
2. **Relying on "Please Do Not Hallucinate" Alone:** Prompt instructions reduce risk; deterministic Python citation whitelists *enforce* it.

## Hands-On Exercise

Read [`../deliverables/prompt-history.md`](../deliverables/prompt-history.md) and run `python3 -m unittest discover -s modules/04-foundation-models-to-production/tests -p "test_*.py" -v` to see `test_rejects_hallucinated_citation` pass.
