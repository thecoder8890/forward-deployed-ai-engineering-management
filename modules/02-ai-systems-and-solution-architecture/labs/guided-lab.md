# Guided Lab: Regulated Architecture, CRM Contract & Failure Trace

## Inputs
- Canonical cases: [`shared/data/cases.json`](../../../shared/data/cases.json)
- Contract schema: [`deliverables/integration-contract.json`](../deliverables/integration-contract.json)
- Blank ADR template: [template-adr.md](./template-adr.md) | Reference: [completed-adr.md](./completed-adr.md)

## Scenario Constraints *(Fictional)*
1. **Restricted data movement:** Customer PII and card numbers must stay inside Meridian Bank's VPC.
2. **Unreliable CRM:** The Spring Boot CRM returns HTTP 503 during nightly batch maintenance and occasionally sends duplicate webhook retries.

## Step-by-Step Instructions
1. Review [deliverables/option-matrix.csv](../deliverables/option-matrix.csv) comparing three options (Turnkey SaaS vs. Full Custom vs. Open Stack in VPC) and verify the weighted sums (`2.95`, `3.65`, `4.30`).
2. Run the contract validator on `CASE-0042` and `CASE-0043`:
   ```bash
   python3 -m unittest discover -s modules/02-ai-systems-and-solution-architecture/tests -p "test_*.py" -v
   ```
3. Inspect [deliverables/request-sequences.md](../deliverables/request-sequences.md) and trace all three required paths: (a) successful `CASE-0042` draft, (b) missing policy `CASE-0043` abstention, and (c) CRM `503` outage recovery.
4. Draft `ADR-001` using [template-adr.md](./template-adr.md) and compare with [completed-adr.md](./completed-adr.md).

## Pass Criteria
- All contract validation unit tests pass.
- Sequence diagram explicitly shows timeout (`2000ms`), single retry, and degraded policy-only fallback on CRM `503`.
- ADR specifies both rejected alternatives and exact conditions that would trigger revisiting the decision.
