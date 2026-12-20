# Independent Challenge — Canary Guardrail & Multi-Artifact Rollback

## Scenario

Meridian Retail Bank plans to deploy Release C, which upgrades both `prompt_template_version` (`prompt-v2.2`) and `policy_index_version` (`idx-2026-03-20-v3`). During canary traffic (10% of analyst requests), `/healthz` and `/readyz` stay `200`, but the abstention rate spikes from 22% to 68%.

## Your Tasks

1. **Extend `ServiceRuntime` in `src/service.py`** (or a scratch copy) to add a `/canary-check` endpoint or helper that evaluates `abstentions_total / requests_total` once `requests_total >= 10` and returns `rollback_recommended: true` if abstention exceeds `0.50` or drops below `0.02`.
2. **Add a unit test** in `tests/test_service.py` simulating 10 `CASE-0043` requests and asserting that the canary guardrail triggers a rollback recommendation even though `/readyz` is still `200`.
3. **Update `deliverables/incident-runbook.md`** with a 4-step triage checklist for a silent retrieval regression (HTTP `200` with abnormal abstention rate).

## Pass Criteria

- Canary guardrail distinguishes healthy traffic (10%–30% abstention) from both broken-index spikes (>50%) and hallucination-risk collapses (<2%).
- Rollback restores both `prompt_template_version` and `policy_index_version` from `release-manifest.json`.
