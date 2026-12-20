# L01 — Data Sources, Contracts & Join Safety

## Client Decision

Meridian's dispute events arrive in `shared/data/m03_events.csv` while policy rules live in `shared/data/policies.json`. Before writing ingestion code, how do you define strict **data contracts** so silent schema drift, negative amounts, or many-to-many SQL join fan-outs never corrupt downstream RAG retrieval?

## Terminology & First Principles

- **Data Contract:** An explicit, machine-checked agreement between data producer (CRM/Card Ledger) and consumer (AI Pipeline) specifying required fields, types, enums (`pending | settled | reversed`), nullability, and PII treatment.
- **Join Fan-Out Trap:** Joining a `cases` table (`1` row per `case_id`) to a `transactions` table (`2` rows for `CASE-0042`: `TX-100` and `TX-101`) and then to `policy_versions` (`2` versions: `v1` and `v2`) produces $1 \times 2 \times 2 = 4$ multiplied rows if you forget to filter by effective date (`as_of`), inflating sum totals and duplicate counts!

*Java / SQL Parallel:* Identical to defining strict JPA `@Entity` constraints (`@NotNull`, `@Min(0)`, `@Enumerated`) and verifying primary/foreign key cardinality before writing a `LEFT JOIN` query in PostgreSQL/Oracle.

### Data Contract & Entity Cardinality Diagram

```mermaid
erDiagram
    CASE ||--|{ TRANSACTION_EVENT : "has 1..N events (CASE-0042 -> TX-100, TX-101)"
    POLICY_DOCUMENT ||--|{ POLICY_VERSION : "retains v1 & v2 (never overwrite)"
    POLICY_VERSION ||--|{ POLICY_CHUNK : "splits into section chunks (SHA-256)"
    CASE {
        string case_id PK
        string customer_id
        date as_of
        string question
    }
    TRANSACTION_EVENT {
        string event_id PK
        string case_id FK
        int amount_minor "Must be >= 0 (INR paise)"
        string state "pending | settled | reversed"
        string customer_email "Redacted at ingest"
    }
    POLICY_CHUNK {
        string chunk_id PK
        string policy_id
        int version
        string section
        date effective_from
    }
```

## Worked Example — Preventing Join Fan-Out on `CASE-0042`

- **Input:** `CASE-0042` (`as_of: 2026-03-15`) has 2 events (`TX-100` pending `125000`, `TX-101` settled `125000`), and `POL-DEMO` has 2 versions (`v1` ended `2025-12-31`, `v2` started `2026-01-01`).
- **Wrong Join:** Joining without effective-date predicate yields 4 rows and doubles `SUM(amount_minor)` to `INR 5,000.00`.
- **Safe Contract Join:** Pre-aggregate or filter `policies` where `effective_from <= as_of AND (effective_to IS NULL OR as_of <= effective_to)` first, yielding exact `2` events (`INR 2,500.00` gross across 1 pending + 1 settled) and `1` active policy version (`v2`).

## Where It Fails & Anti-Patterns

1. **Floating-Point Currency Columns:** Storing `1250.00` as `float` causes `1250.0000000000002` equality bugs in reconciliation; always enforce integer `amount_minor`.
2. **Silent Null Coercion:** Converting missing `case_id` to `""` instead of quarantining `EVT-BAD-3` hides broken upstream producers.

## Hands-On Exercise

Inspect [`../deliverables/data-dictionary.md`](../deliverables/data-dictionary.md) and trace which validation rule catches `EVT-BAD-1`, `EVT-BAD-2`, and `EVT-BAD-3` in `shared/data/m03_events.csv`.
