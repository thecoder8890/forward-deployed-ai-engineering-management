# Data Dictionary — Meridian Card-Dispute Data Layer

## 1. Dispute Events (`shared/data/m03_events.csv`)

| Column | Type | Required | Rule / Handling |
|---|---|---|---|
| `event_id` | string | Yes | Business key; exact duplicates after first occurrence are counted & dropped |
| `case_id` | string | Yes | Empty `case_id` quarantined as `missing_case_id` |
| `customer_email` | string | Yes (raw) | Replaced with `[REDACTED_EMAIL]` prior to downstream storage |
| `merchant` | string | Yes | Trimmed uppercase merchant descriptor |
| `amount_minor` | int | Yes | Non-negative integer in minor currency units (`125000` = `1,250.00`); negative quarantined |
| `currency` | string | Yes | 3-letter ISO currency code (`INR`, `USD`) |
| `state` | enum | Yes | Allowed: `pending`, `settled`, `reversed`; others quarantined |
| `event_time` | ISO-8601 | Yes | Event timestamp used for temporal ordering |

## 2. Policy Chunks (`shared/data/policy_chunks.json`)

| Field | Description |
|---|---|
| `chunk_id` | Deterministic key: `{policy_id}-v{version}-s{section}-c0` |
| `effective_from` / `effective_to` | Inclusive active window; `effective_to: null` means currently active |
| `status` | `active` or `superseded` |
| `content_sha256` | First 16 hex chars of SHA-256 hash for tamper/drift detection |
