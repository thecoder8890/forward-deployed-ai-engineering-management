# L04 — CI/CD Delivery Pipeline & Atomic Release Manifests

## Client Decision

After a routine Tuesday update, analysts report wrong policy citations. Platform Engineering reverts the container image to Monday's Git tag—yet the wrong citations continue! Why did a standard Git revert fail, and how do **atomic release manifests** prevent it?

## Terminology & First Principles

In traditional Spring Boot services, behavior is determined almost entirely by the compiled `.jar` artifact. In enterprise AI services, output behavior is a **5-tuple**:
$$\text{AI Release Bundle} = (\text{app\_version},\ \text{prompt\_template\_version},\ \text{model\_id},\ \text{policy\_index\_version},\ \text{approval\_policy\_version})$$

If you store prompts or `policy_chunks.json` in an unversioned mutable bucket, rolling back the Python container image leaves the broken prompt or index live. Locking all five versions inside an immutable **`deliverables/release-manifest.json`** guarantees deterministic promotion and rollback.

### Quality-Gated AI CI/CD Pipeline

```mermaid
flowchart LR
    PR["Git Commit / PR<br/>(Code + Prompt + Policy)"] --> UT["1. Unit & Contract Tests<br/>(M02-M09 unittest suites)"]
    UT --> EV["2. 24-Case Eval Gate<br/>(Citation >= 90%, Abstention = 100%,<br/>0 Forbidden Violations)"]
    EV --> SEC["3. Security & Rollback Gate<br/>(M09 controls + M06 rehearsal)"]
    SEC --> MAN["4. Mint Immutable Bundle<br/>(release-manifest.json)"]
    MAN -->|"All Gates Pass"| CAN["5. Canary Rollout (10% -> 100%)"]
    EV -.->|"Any Gate Fails"| BLK["Block Deployment"]
```

## Worked Example — Inspecting `deliverables/release-manifest.json`

Our verified manifest (`rel-2026-03-15-a`) binds:
- `app_version`: `"1.0.0"`
- `prompt_template_version`: `"prompt-v2.1-grounded-abstain"`
- `model_id`: `"deterministic-local-rag-v1"`
- `policy_index_version`: `"idx-2026-03-15-pol-demo-v2"` (`index_integrity: "verified"`)
- `approval_policy_version`: `"hitl-v1.0"`
- `rollback_target`: `"rel-2026-03-01-baseline"`

Every HTTP response attaches `X-Release-Id: rel-2026-03-15-a`, making every analyst screenshot immediately traceable to all five versions.

## Where It Fails & Anti-Patterns

1. **Mutable `:latest` Tags:** Deploying `model: latest` or overwriting `policy_chunks.json` in place destroys reproducibility.
2. **Skipping Eval Gate in CI:** Merging a "small prompt tweak" without running `eval_runner.py` silently breaks `CASE-0043` abstention.

## Hands-On Exercise

Open [`../deliverables/release-manifest.json`](../deliverables/release-manifest.json) and verify that its `verified_eval_benchmark` block matches Module 04's measured `benchmark.csv` values exactly.
