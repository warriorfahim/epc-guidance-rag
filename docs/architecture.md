# Architecture

A small retrieval-augmented generation (RAG) app over 11 GOV.UK pages about Energy Performance
Certificates (EPCs) and minimum energy efficiency standards. Demo only, not legal or professional
advice.

## Pipeline

```text
data/sources.txt
      |  fetch   (GOV.UK Content API, text only)
      v
data/raw/*.txt
      |  ingest  (chunks of up to 200 words, 40 overlap)
      v
data/chunks.jsonl            (280 chunks)
      |  index   (BAAI/bge-small-en-v1.5 embeddings, FAISS IndexFlatIP)
      v
data/index.faiss
      |  retrieve (top 3 chunks for a question)
      v
answer  -> prompt with numbered sources -> LLM -> answer with citations
```

`data/raw/`, `chunks.jsonl` and the index are not committed. They are rebuilt from `sources.txt`.

## Modules (`src/ragdemo/`)

| Module | Role |
| --- | --- |
| `fetch.py` | Downloads the pages listed in `data/sources.txt`. Never run its `discover` command: it overwrites the list. |
| `chunking.py`, `ingest.py` | Split page text into overlapping chunks and write `chunks.jsonl`. |
| `index.py` | Embeds the chunks and builds the FAISS index. |
| `retrieve.py` | `Retriever`: search by `dense` (used by the app), `bm25` or `hybrid` mode. |
| `hybrid.py` | BM25 plus reciprocal-rank fusion, used only for the experiment. |
| `answer.py` | Builds the prompt (use only the sources, cite them, keep current and proposed rules apart, say when the sources lack the answer). |
| `llm.py` | Backends: `ollama` (default, `qwen2.5:7b`), `openrouter`, `hf`, `none`. |
| `service.py`, `api.py` | `ask()` returns the answer and numbered sources. FastAPI exposes `GET /health` and `POST /ask`. |
| `bootstrap.py` | `ensure_data()`: builds the chunks and index on first start if they are missing. |
| `evaluate.py`, `chunk_check.py`, `answer_check.py` | Evaluation scripts. See [evaluation.md](evaluation.md). |

## Interfaces

- **Streamlit app (`app.py`).** The retriever is cached once per process. With `PUBLIC_DEMO=1` it
  forces the OpenRouter backend, shows a third-party notice and caps the answer at 1500 tokens
  (400 otherwise).
- **API.** `POST /ask` returns `answer`, `llm_used` and `sources`. If no model is usable, `answer`
  is null, `llm_used` is false and the sources are still returned. There is no authentication or
  rate limiting.

## Deployment

- **Local:** Ollama on the same computer; the data is built once with the commands in the README.
- **Live demo:** Streamlit Community Cloud with the OpenRouter free-tier model. The host has no
  stored index, so after a restart the first question downloads the pages and builds the index.
  The API key is a host secret and is never committed.
- **Site:** a GitHub Pages page embeds the live app and shows the README.
- **Docker:** a `Dockerfile` for the API exists but has never been built or run.

## Design choices and limits

- Search is dense only. Hybrid search was tried and not adopted (see [evaluation.md](evaluation.md)).
- Only web page text is used; linked PDFs and tables are not handled well (tables are flattened).
- Pages date from 2015 to 2026, so retrieved passages can be out of date or describe proposals.
- The model can still ignore the prompt rules; answers must be checked against the cited sources.
