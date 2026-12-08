# Evaluation

All numbers come from the files in `results/`. Small samples and single runs: read them as rough
indications.

## Questions

- `eval/eval_questions.csv`: 40 questions with answers in the pages (2 to 5 per page).
- `eval/out_of_scope_questions.csv`: 8 questions the pages do not answer.
- `eval/answer_spans.csv`: the phrase expected in the answer chunk for each question.

The questions and answer phrases were drafted by an AI assistant (Claude) from the source pages and
reviewed by the author. Answer phrases were checked by script to appear in the chunks. Wording is
close to the source text, so retrieval scores may be optimistic.

## Retrieval

Share of the 40 questions where the expected page, or the chunk with the answer phrase, was in the
top results (`results/evaluate.txt`, `results/chunk_check.txt`).

| Measure | Top 1 | Top 3 | Top 5 |
| --- | --- | --- | --- |
| Expected page | 0.85 | 0.95 | 0.97 |
| Chunk with the answer phrase | 0.60 | 0.82 | 0.88 |

For 7 of 40 questions the answer chunk was not in the 3 sent to the model.

## Hybrid search experiment (not adopted)

The pass mark was written on 2026-12-01 before the run: at least 36 of 40 on top-3 chunk and at
least 38 of 40 on top-3 page (`results/hybrid_pass_mark.md`).

| Measure | Dense | Hybrid |
| --- | --- | --- |
| Chunk, top 3 | 0.82 (33/40) | 0.85 (34/40) |
| Page, top 3 | 0.95 (38/40) | 0.95 (38/40) |

The chunk mark was not met, so the app keeps dense search.

## Answer check

19 questions: one answerable question per page (11) and all 8 out-of-scope questions. One run per
model. Marks were drafted by an AI assistant (Claude) and reviewed by the author, so marking was not
independent of AI.

| | `qwen2.5:7b` (Ollama, 400 tokens) | OpenRouter free model (1500 tokens) |
| --- | --- | --- |
| Answerable: correct (of 11) | 9 | 10 |
| Answerable: grounded | 9 | 11 |
| Answerable: citations point to the right source | 9 | 11 |
| Out of scope: refused (of 8) | 8 | 8 |
| Out of scope: added outside facts | 0 | 0 |

- `qwen2.5:7b` failures: minimum EPC rating for domestic lettings (expected page not in the top 3;
  the model said it could not answer) and who enforces the non-domestic standard (the model guessed
  local authorities).
- Citation rule: a citation counted as right when the answer mainly cited the correct guide. Two
  OpenRouter answers (furnished holiday let; penalty for a non-dwelling) each had one sentence citing
  the wrong guide and still count as right. A stricter rule would give 9 of 11.
- OpenRouter failure: who enforces the non-domestic standard (the passage was not retrieved).

Full answers and notes: `results/answer_check.md`, `results/answer_check_openrouter.md`. The
difference between the models is one or two questions and does not show that one is better.

## API check

`results/api_check.txt`: `/health` and `/docs` returned 200; one `/ask` call returned an answer and
3 sources in 99.6 seconds; a blank question, a 501-character question and `k=11` returned 422.

## Not measured

- The live app itself (only the model it uses, on the same 19 questions).
- Answer quality across all 40 questions.
- Hugging Face backend, the Docker image, load or rate limits.

## Repeat

```powershell
python -m ragdemo.evaluate --misses
python -m ragdemo.chunk_check
python -m ragdemo.answer_check --sample 30 --out results/answer_check_new.md
```
