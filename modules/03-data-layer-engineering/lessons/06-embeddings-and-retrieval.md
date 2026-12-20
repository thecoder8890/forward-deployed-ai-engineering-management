# L06: Embeddings and Retrieval

**Client decision:** Your team needs to understand how vector similarity actually works before choosing between a lightweight lexical retriever (BM25/TF-IDF) and a dense embedding model—and how metadata filtering prevents retrieving superseded `POL-DEMO` v1.

## Prerequisites & Glossary
- Completed [L05](./05-chunking-strategies.md).

## Cosine Similarity From First Principles (2D Hand Calculation)
An embedding maps text to a numeric vector $\mathbf{a} = [a_1, a_2, \dots, a_n]$. **Cosine similarity** measures the angle between two vectors (independent of vector length):

$$\cos(\theta) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\| \, \|\mathbf{b}\|}$$

### Worked 2D Numerical Example
Let query vector $\mathbf{q} = [3, 4]$ and two candidate policy chunks be $\mathbf{d}_1 = [6, 8]$ (exact match direction) and $\mathbf{d}_2 = [4, 3]$ (partially related):
1. **Norms:** $\|\mathbf{q}\| = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$; $\|\mathbf{d}_1\| = \sqrt{36 + 64} = 10$; $\|\mathbf{d}_2\| = \sqrt{16 + 9} = 5$.
2. **Dot products:** $\mathbf{q} \cdot \mathbf{d}_1 = (3)(6) + (4)(8) = 18 + 32 = 50$; $\mathbf{q} \cdot \mathbf{d}_2 = (3)(4) + (4)(3) = 24$.
3. **Cosine similarities:**
   - $\cos(\mathbf{q}, \mathbf{d}_1) = \frac{50}{5 \times 10} = \mathbf{1.00}$
   - $\cos(\mathbf{q}, \mathbf{d}_2) = \frac{24}{5 \times 5} = \mathbf{0.96}$

## Why Metadata Filtering Must Run Before Ranking
Suppose `POL-DEMO` v1 (`effective_to: 2025-12-31`) has cosine similarity `0.97` to a March 2026 query, while active `POL-DEMO` v2 (`effective_from: 2026-01-01`) has `0.95`. Without pre-filtering by `effective_from <= as_of <= effective_to`, semantic search returns the illegal superseded rule!

## Lexical Baseline vs. Semantic Search
- **Lexical (BM25 / token overlap):** Fast, deterministic, zero GPU/API cost, excels on exact identifiers (`POL-DEMO`, `TX-100`, `INR`, `4.2`). Fails on pure synonyms ("double billed" vs. "duplicate entry").
- **Semantic (Dense Embeddings):** Captures synonyms and paraphrases, but can blur exact IDs and requires an embedding model.
- **Enterprise best practice:** **Metadata filter + Hybrid retrieval (Lexical + Semantic)**—using our deterministic lexical + domain-synonym index for offline reproducibility and optional embeddings in production.

## Independent Exercise
Compute $\cos(\mathbf{a}, \mathbf{b})$ by hand for $\mathbf{a} = [1, 0]$ and $\mathbf{b} = [0, 1]$, and interpret what a score of `0.0` means for abstention on `CASE-0043`. Check [assessment/solutions.md](../assessment/solutions.md).
