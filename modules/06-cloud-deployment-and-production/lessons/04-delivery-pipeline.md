# L04: Delivery Pipeline & Release Manifests

**Client decision:** Reverting the Docker image tag after a bad release failed to fix broken citations—because the prompt template and policy chunk index had changed independently in S3! You must bind all five moving parts into a single immutable **Release Manifest**.

## Five Artifacts Bound Together (`deliverables/release-manifest.json`)
```json
{
  "release_id": "rel-2026.03.15-a",
  "code_version": "1.0.0",
  "prompt_version": "prompt-v1.1.0",
  "model_id": "offline-deterministic-v1",
  "config_version": "cfg-v1.0.0",
  "policy_index_sha256": "m03-etl-v1.0.0"
}
```

## Automated CI/CD Gate Sequence
1. **Unit & Contract Tests:** M02 contract checks, M03 reconciliation, M05 approval invariants.
2. **Held-Out Regression Eval:** M04 `eval_runner.py` (must satisfy `citation_correctness >= 0.94` and `appropriate_abstention == 1.0`).
3. **Package & Manifest Pin:** Build artifact and emit `release-manifest.json`.
4. **Local Smoke Test:** Start service, hit `/healthz`, `/readyz`, and `POST /analyze` with `CASE-0042` and `CASE-0043`.

## Review Question
*Why might reverting application code alone fail to restore previous answers?*  
**Answer:** Because AI behavior depends on the 5-tuple `(code, prompt, model, config, policy index)`. Reverting only code leaves a newer broken prompt, model endpoint, or stale index active.
