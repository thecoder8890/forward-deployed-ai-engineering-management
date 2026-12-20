# L01: Translate Requirements into a Design

**Client decision:** Meridian's charter (`M01`) sets a target of ≥20% faster active touch time with ≤2% unsupported recommendations and zero unapproved CRM writes. Your architecture review board asks: *"What measurable Service Level Objectives (SLOs) and automated tests prove this design meets the charter?"*

## Prerequisites & Glossary
- [Module 01 problem-statement.md](../../01-fde-foundations-and-client-solutioning/deliverables/problem-statement.md) and [GLOSSARY.md](../../../GLOSSARY.md) (`SLO`, `ADR`, `HITL`).

## Charter-to-Requirement-to-Test Mapping

Just as a Spring Boot microservice translates business SLAs into HTTP timeouts, circuit breakers, and integration tests, an FDE maps every charter goal to a testable engineering requirement:

| Requirement ID | Category | Concrete Target *(Assumed Pilot SLO)* | Automated / Operational Verification |
|---|---|---|---|
| `REQ-F1` | Functional | Return grounded policy citation (`policy_id`, `version`, `section`) for answerable disputes | Held-out 24-case eval (`M04`) |
| `REQ-F2` | Functional | Return `status: "insufficient_evidence"` with `citations: []` when no active policy matches | `CASE-0043` contract test |
| `REQ-Q1` | Latency | p95 draft generation ≤ 2,500 ms (excluding CRM outage fallback) | Load/latency benchmark (`M04`/`M06`) |
| `REQ-Q2` | Availability | 99.5% daytime availability; graceful degradation when LLM or CRM is down | Fault-injection test (`M06`) |
| `REQ-S1` | Security / AuthZ | Zero CRM writes without signed reviewer approval bound to `draft_version` | Approval state-machine test (`M05`/`M09`) |
| `REQ-S2` | Privacy | Zero raw PAN/email in logs or external prompts | Redaction unit test (`M06`/`M09`) |

## Worked Example: Tracing `CASE-0042` Against Trust Boundaries
1. **Input:** Redacted JSON (`CASE-0042`, `amount_minor: 125000`, `currency: "INR"`).
2. **Trust Boundary 1 (CRM → Assistant):** Only redacted fields cross; raw PAN and customer email stay inside the CRM VPC.
3. **Trust Boundary 2 (Assistant → Reviewer UI):** Assistant emits a typed draft (`case_note_written: false`).
4. **Trust Boundary 3 (Approval Service → CRM Write):** Only executed when an authenticated reviewer approves the exact `draft_version`.

## Where This Fails & How to Detect It
- **Failure mode:** Writing untestable requirements like *"the AI should be fast and accurate."*
- **Detection signal:** Launch week arrives and engineering, ops, and compliance argue over what "good enough" means.

## Independent Exercise
Add a requirement `REQ-Q3` for **Policy Freshness** (how quickly a newly published `POL-DEMO` v3 must appear in search results) and specify its exact automated verification test. Compare with [deliverables/system-context.md](../deliverables/system-context.md).
