# Case Study — Zero-Downtime Rollback Under a Broken Policy Index

> **Teaching Scenario Notice:** Meridian Retail Bank, incident figures, and stakeholder comments below are synthetic teaching materials designed for self-study.

## Client & Baseline

Meridian Retail Bank's dispute support team processes ~10,000 card-dispute cases per month (hypothetical baseline). Following Modules 03–05, the assistant runs behind an internal API gateway serving 120 analysts during business hours.

## Incident Trigger

During a Tuesday policy refresh, an operations script uploaded a truncated `policy_chunks.json` file alongside a minor application patch (`rel-2026-03-16-b`). Because the container process started cleanly, `/healthz` returned `200`. Under a naive deployment without `/readyz` index verification, analysts would have received uncited abstentions across all active cases.

## Stakeholder Constraints

- **Platform Engineering (Simulated):** *"We cannot restart pods every time a policy file updates, and we cannot approve a deployment that puts customer PANs or emails into CloudWatch logs."*
- **Operations Lead (Simulated):** *"If the assistant fails, analysts must see an immediate fallback notice and switch to manual policy search within 30 seconds."*

## Architecture & Trade-Offs

| Option | Pros | Cons | Decision |
| :--- | :--- | :--- | :--- |
| Code-only Git revert | Fast, familiar CI/CD | Leaves corrupted policy index mounted; fails to restore answers | Rejected |
| Immutable release bundle (`release-manifest.json`) + `/readyz` checksum gate | Blocks faulty release before traffic shift; atomic rollback | Requires versioning index artifacts alongside code images | **Selected** |
| Synchronous manual smoke test before cutover | Simple for small teams | Slow and error-prone under urgent policy patches | Supplemented by automated rehearsal |

## Measurable Impact (Observed Locally)

In `src/rollback_rehearsal.py`, Release B failed `/readyz` (`503 empty_policy_index`) in `< 1 ms` locally, prevented `CASE-0042` from receiving degraded output (`503 SERVICE_NOT_READY`), and restored Release A with identical `POL-DEMO v2 §4.2` citations on the next step.
