# Independent Challenge: Healthcare De-Identification & Policy Version Update

## Task
1. Add a synthetic `POL-DEMO` v3 entry effective `2026-07-01` to a *temporary copy* of `policies.json`, setting `effective_to: "2026-06-30"` on v2.
2. Re-run `build_section_chunks()` and verify that:
   - March 2026 queries still resolve to v2.
   - July 2026 queries resolve to v3.
   - Zero duplicate `chunk_id` values exist.
3. Extend `process_events()` in a scratch script to also redact phone numbers (`+91-XXXXXXXXXX`) and verify no raw identifier survives into the accepted output.

## Pass Criteria
- Historical queries (`as_of: 2026-03-15`) remain bit-for-bit reproducible after adding v3.
- Every quarantined record has exactly one deterministic `quarantine_reason`.
