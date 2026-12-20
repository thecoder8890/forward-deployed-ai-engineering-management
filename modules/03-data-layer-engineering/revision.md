# Module 03 One-Page Revision & Interview Prep

## Key Decisions to Remember
1. **Reconcile every row:** `input == accepted + duplicates + rejected` with one deterministic quarantine reason per bad row.
2. **Redact upstream of indexing:** Never put raw PII/PHI into a vector index and hope prompts hide it.
3. **Chunk by policy structure, not blind character counts:** Keep rules and their `Exception:` clauses together.
4. **Filter by `effective_from`/`effective_to` before similarity ranking:** Preserves historical auditability and blocks superseded rules.

## 5 FDE Interview Questions & Concise Answers
1. **Q: A RAG system retrieves the right policy section but misses its exception clause. What do you fix first?**  
   *A:* Fix the chunker (switch to section/hierarchical chunking with header carryover) rather than tweaking prompts.
2. **Q: Why keep superseded policy versions in the index?**  
   *A:* Audits and historical disputes evaluated `as_of` an earlier date must reproduce the exact rule in force at that time.
3. **Q: How do you guarantee an ETL pipeline is idempotent on Kafka retries?**  
   *A:* Deduplicate on stable business keys (`event_id`, deterministic `chunk_id`) and hash content (`content_sha256`).
4. **Q: When would you choose Python over PySpark?**  
   *A:* When data fits comfortably on one machine (under tens of GBs) and Spark's JVM/cluster overhead adds cost without benefit.
5. **Q: Why isn't cosine similarity alone enough for regulated policy retrieval?**  
   *A:* Superseded and active policy versions have nearly identical text and cosine scores; deterministic metadata filters are mandatory.
