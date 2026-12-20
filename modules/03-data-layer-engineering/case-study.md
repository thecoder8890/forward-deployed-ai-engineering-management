# Case Study: Healthcare De-Identification & Automotive Research Search *(Fictional Teaching Cases)*

> **Provenance Notice:** HIPAA Safe Harbor de-identification principles reflect official HHS guidance. The hospital, automaker, and Meridian Bank numbers below are **fictional teaching scenarios**.

## Mini-Case 1: Healthcare Clinical Note De-Identification
- **Problem:** A hospital network wants an internal RAG assistant over discharge summaries.
- **Data Layer Control:** Before chunking or embedding, an ETL stage strips the 18 HIPAA Safe Harbor identifiers (names, MRNs, exact admission dates, phone numbers) and replaces them with deterministic tokens while logging lineage hashes. Unparsed PDFs are quarantined—never indexed blindly.
- **Lesson:** Redaction must occur *upstream* of indexing; once PII is embedded into a vector store, removing it cleanly is operationally painful.

## Mini-Case 2: Automotive R&D Document Search
- **Problem:** An automotive OEM's safety engineers search 40,000 test reports for braking-distance exceptions under wet-road conditions.
- **Failure with Fixed Chunking:** 500-token fixed chunks split "Pass" tables from the footnote *"Exception: invalid below 4°C tire temperature."*
- **Fix:** Hierarchical section + table-caption chunking preserved footnotes alongside tables, lifting exception recall from 62% to 96% *(illustrative)* without changing the LLM.
