# L05 — Document Chunking Strategies (Fixed vs. Section-Aware)

## Client Decision

Your policy text contains a critical rule followed by an `"Exception:"` clause (e.g., *pending authorization holds cannot be disputed as duplicates; Exception: if the merchant explicitly confirms double-capture in writing*). How you split documents determines whether the LLM sees the exception—or gives legally wrong advice!

## Terminology & First Principles

- **Fixed-Length Chunking (with Overlap):** Slices text every $N$ characters/tokens (e.g., `size = 140`, `overlap = 20`). Easy to code, but routinely chops a rule apart from its `Exception:` clause or splits a table header from its rows.
- **Structure / Section-Aware Chunking:** Splits along natural document headings (`§4.1`, `§4.2`, `§5.1`) so every rule stays bound to its heading, exceptions, and effective-date metadata.

### Fixed-Length vs. Section-Aware Chunking Impact

```mermaid
flowchart TB
    DOC["POL-DEMO v2 §4.2<br/>Rule: Pending vs. Settled Hold...<br/>Exception: Written merchant double-capture confirmation..."]
    DOC --> FIX["Fixed 140-char Chunker"]
    DOC --> SEC["Section-Aware Chunker (Selected)"]
    FIX --> F1["Chunk f0: Rule text ONLY<br/>(Exception cut off!)"]
    FIX --> F2["Chunk f1: Exception fragment<br/>(Lost parent rule context!)"]
    SEC --> S1["Chunk POL-DEMO-v2-s4.2-c0<br/>Full Heading + Rule + Exception INTACT<br/>+ Version Metadata Attached"]
```

## Worked Example — Measured Comparison (`deliverables/chunk-comparison.csv`)

Running `src/pipeline.py` on `shared/data/policies.json` (`4` sections containing `Exception:` clauses):
- **`fixed_140_overlap_20`:** Fragments the 6 sections into many small chunks, severing `Exception:` clauses from their parent rules so retrieval frequently returns a rule *without* its exception.
- **`section_based`:** Produces exactly `6` cohesive chunks where **4/4 (`100%`) of `Exception:` clauses remain intact** alongside their parent rule and exact section number.

## Mini-Case — Automotive Research Document Search

In an automotive OEM R&D search engine (engineering specs, thermal tolerances, safety recalls), fixed-size token chunking splits a torque-specification table across two chunks, detaching the unit (`N·m` vs `ft-lb`) from the numeric cell. Structure-aware chunking preserves full specification subsections and tables as atomic units.

## Where It Fails & Anti-Patterns

1. **Oversized Chunks (4,000+ Tokens):** Dumping an entire chapter into one chunk dilutes embedding similarity and blows up Module 08's per-case token budget (`INR 1.67/case` ceiling).
2. **Chunking Without Metadata Inheritance:** Leaving `policy_id`, `version`, and `effective_from` only on Page 1 instead of attaching them to every single chunk.

## Hands-On Exercise

Open [`../deliverables/chunk-comparison.csv`](../deliverables/chunk-comparison.csv) and compare `chunk_count`, `avg_chars`, and `exceptions_intact` between `fixed_140_overlap_20` and `section_based`.
