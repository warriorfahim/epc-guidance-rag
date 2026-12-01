# Pass mark: hybrid search

Written by the author on 2026-12-01, before the experiment was run.

> Adopt hybrid search if the top-3 chunk score is at least 0.88 (now 0.82), and the top-3 page score is no lower than 0.95 (now 0.95).

Clarified by the author before the run: scores print to 2 decimals, so the exact value counts. The chunk mark needs at least 36 of 40 questions (now 33 of 40). The page mark of 0.95 is 38 of 40.

## Result (2026-12-01)

Same questions, chunks and index for both runs. Outputs: `chunk_check.txt`, `evaluate.txt`, `chunk_check_hybrid.txt`, `evaluate_hybrid.txt`.

| Score | Dense (current) | Hybrid |
| --- | --- | --- |
| Chunk top 1 | 0.60 | 0.65 |
| Chunk top 3 | 0.82 | 0.85 |
| Chunk top 5 | 0.88 | 0.90 |
| Page top 1 | 0.85 | 0.82 |
| Page top 3 | 0.95 | 0.95 |
| Page top 5 | 0.97 | 1.00 |

- Chunk top 3: 34 of 40, needed 36. Not met.
- Page top 3: 38 of 40, needed 38. Met.

**Verdict: do not adopt hybrid search.** The app keeps dense search.
