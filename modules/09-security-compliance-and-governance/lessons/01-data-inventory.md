# L01 — Data Inventory & Trust Boundaries

## Client Decision

Meridian Retail Bank's Data Protection Officer (DPO) asks: *"Before we authorize even a 20-analyst pilot, show me every data field crossing a network boundary, where it is stored, and what happens to customer PII."*

## Trust Boundaries (Java Enterprise Parallel)

In a Spring Boot banking architecture, crossing from the Core Ledger zone into an Analytics or external LLM zone requires explicit Data Loss Prevention (DLP) filtering and contract schemas. In an AI assistant, the same rule holds: **minimize data before it ever reaches the model or log sink**.

| Data Field | Classification | Needed by AI? | Treatment Before AI Layer |
| :--- | :--- | :---: | :--- |
| `case_id`, `merchant_name`, `amount_minor`, `state` | Internal / Operational | Yes | Passed verbatim (non-identifying) |
| `customer_email`, `phone`, `card_pan` | Confidential PII / PCI | **No** | Stripped/redacted at M03 ingest & M06 log filter |
| `policy_chunks.json` (`POL-DEMO` v2) | Internal Policy | Yes | Version-pinned, read-only index |
| `reviewer_id`, `approval_id` | Audit Metadata | Yes | Logged in immutable audit trail |

## Where It Fails

Teams often redact PII in the database table but forget free-text fields (`question`, `merchant_memo`, or exception stack traces), leaking emails and card numbers into prompts and centralized logs.

## Exercise

Inspect [`../deliverables/data-inventory.csv`](../deliverables/data-inventory.csv) and identify which two fields are strictly prohibited from entering the prompt context or log sink.
