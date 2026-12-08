# EPC guidance RAG

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://epc-guidance-search.streamlit.app)

> **Demo only, not legal or professional advice; check the current GOV.UK guidance.**

Ask questions about GOV.UK guidance on Energy Performance Certificates (EPCs) and minimum energy
efficiency standards. The app finds passages in 11 saved pages, asks a language model to answer
from those passages only, with numbered citations, and shows the passages used.

It is a personal portfolio project, built by adapting a reused retrieval engine to this subject.
It runs on one computer, and a demo is hosted on Streamlit Community Cloud (see [Live demo](#live-demo)).

More detail: [docs/architecture.md](docs/architecture.md) and [docs/evaluation.md](docs/evaluation.md).

## Live demo

**<https://epc-guidance-search.streamlit.app>**

The demo differs from the version measured below, so read it with these points in mind:

- **Different model.** It sends your question and the 3 passages to [OpenRouter](https://openrouter.ai),
  a third-party service, using a free-tier model (default `baidu/ernie-5.5-flash-preview:free`).
  The results in this README are for `qwen2.5:7b` on a local Ollama server, so they do not describe
  the demo. Do not enter personal information.
- **Lightly checked.** One answer-check run with the demo's default model is reported
  [below](#answer-check-with-the-demos-model): 19 questions, one run. It is not a test of the live
  app itself. One trial on the live app, asking for the minimum EPC rating for a non-domestic rented property, matched the source on the
  rating, the dates, the excluded tenancies and the coverage questions. It also said the sources
  mention no proposed changes, although the page links to "EPC B implementation" (outside the 3
  passages the model saw). An earlier local trial of the same question with `qwen2.5:7b` on Ollama
  gave the right rating but a garbled, partly backwards paragraph on exceptions. One trial each says
  little about either model.
- **Slow first visit.** There is no stored index on the host. After a restart or a period of
  inactivity, the first question downloads the 11 pages from GOV.UK, builds the index, and loads the
  embedding model, which took about 2.5 minutes on my laptop and may differ on the host. Later
  questions are quicker. Because the pages are downloaded again, they may differ from the copies
  measured here if GOV.UK has changed them.
- **No rate limiting.** Anyone can use it, and the free model's quota can run out, in which case the
  app shows an error instead of an answer.
- **Not advice.** The app repeats the warning: demo only, not legal or professional advice; check
  the current GOV.UK guidance.

## How it works

1. `fetch` downloads the pages listed in `data/sources.txt` as text, using the GOV.UK Content API.
2. `ingest` splits them into chunks of up to 200 words, overlapping by 40 (280 chunks).
3. `index` embeds the chunks with `BAAI/bge-small-en-v1.5` and builds a FAISS index.
4. For each question, the 3 closest chunks go to the model: `qwen2.5:7b` on a local
   [Ollama](https://ollama.com) server by default.

The prompt tells the model to use only the sources, cite them, keep current rules separate from
proposed or future ones, and say when the sources do not contain the answer. It does not always do
so: see [Answer check](#answer-check).

The code can also call OpenRouter or Hugging Face, which sends the question and passages to a third
party. OpenRouter is used by the live demo. Hugging Face was not run in this project.

## Documents

| Page | Updated |
| --- | --- |
| [Domestic private rented property: minimum energy efficiency standard, landlord guidance](https://www.gov.uk/guidance/domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-guidance) | 2026-05-05 |
| [Non-domestic private rented property: minimum energy efficiency standard, landlord guidance](https://www.gov.uk/guidance/non-domestic-private-rented-property-minimum-energy-efficiency-standard-landlord-guidance) | 2026-05-05 |
| [PRS exemptions and Exemptions Register evidence requirements](https://www.gov.uk/government/publications/private-rented-sector-minimum-energy-efficiency-standard-exemptions/guidance-on-prs-exemptions-and-exemptions-register-evidence-requirements) | 2026-05-05 |
| [Domestic minimum energy efficiency standards enforcement (Energy Independence Bill factsheet)](https://www.gov.uk/government/publications/energy-independence-bill-factsheets/domestic-private-rental-sector-minimum-energy-efficiency-standards-enforcement) | 2026-11-04 |
| [Reforms to the Energy Performance of Buildings regime, partial government response](https://www.gov.uk/government/consultations/reforms-to-the-energy-performance-of-buildings-regime/outcome/reforms-to-the-energy-performance-of-buildings-regime-partial-government-response) | 2026-03-09 |
| [EPCs for the marketing, sale and let of dwellings](https://www.gov.uk/government/publications/energy-performance-certificates-for-the-construction-sale-and-let-of-dwellings/a-guide-to-energy-performance-certificates-for-the-marketing-sale-and-let-of-dwellings) | 2017-12-11 |
| [EPCs for the construction, sale and let of non-dwellings](https://www.gov.uk/government/publications/energy-performance-certificates-for-the-construction-sale-and-let-of-non-dwellings--2/a-guide-to-energy-performance-certificates-for-the-construction-sale-and-let-of-non-dwellings) | 2017-12-11 |
| [EPCs for your business premises](https://www.gov.uk/energy-performance-certificate-commercial-property) | 2017-08-17 |
| [Air conditioning inspections for buildings](https://www.gov.uk/government/publications/air-conditioning-inspections-for-buildings/a-guide-to-air-conditioning-inspections) | 2026-11-05 |
| [Display Energy Certificates and advisory reports for public buildings](https://www.gov.uk/government/publications/display-energy-certificates-and-advisory-reports-for-public-buildings/a-guide-to-display-energy-certificates-and-advisory-reports-for-public-buildings) | 2015-08-10 |
| [Energy Performance of Buildings Certificates: notes and definitions](https://www.gov.uk/guidance/energy-performance-of-buildings-certificates-notes-and-definitions) | 2021-05-25 |

Contains public sector information licensed under the
[Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

The downloaded text is not stored in this repository. Dates are those reported when the pages were
downloaded for this project.

## Run it

Tested on Windows 10 with Python 3.12 and PowerShell. [Ollama](https://ollama.com) must be installed.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt -r requirements-dev.txt
pip install -e .

python -m ragdemo.fetch fetch
python -m ragdemo.ingest
python -m ragdemo.index
ollama pull qwen2.5:7b
streamlit run app.py --server.address 127.0.0.1
```

Do not run `python -m ragdemo.fetch discover`: it overwrites `data/sources.txt`.

GOV.UK pages change, and the requirements set only minimum package versions, so a fresh setup may
not reproduce the results below exactly.

## API

```powershell
uvicorn ragdemo.api:app
```

Then open <http://127.0.0.1:8000/docs>. There are two endpoints, `GET /health` and `POST /ask`.
The API has **no authentication or rate limiting**, so do not expose it to a network.

A local check ([results/api_check.txt](results/api_check.txt)) found:

- `/health` and `/docs` responded with status 200.
- One `/ask` request returned an answer and 3 sources in 99.6 seconds. It was evaluation
  question 1, and the model failed to answer it, as in the answer check below.
- A blank question, a 501-character question and `k=11` were each rejected with status 422.

## Evaluation

### How the questions were made

The questions and answer phrases were drafted by an AI assistant (Claude) from the source pages,
then reviewed by me. Answer phrases were checked by script to appear in the chunks. Wording is close
to the source text, so retrieval scores may be optimistic.

There are 40 questions with answers in the pages (2 to 5 per page) and 8 out-of-scope questions.

### Retrieval

Share of the 40 questions for which search found the expected page, or the chunk holding the answer
phrase, in its top results. The app uses the top 3.

| Measure | Top 1 | Top 3 | Top 5 |
| --- | --- | --- | --- |
| Expected page | 0.85 | 0.95 | 0.97 |
| Chunk with the answer phrase | 0.60 | 0.82 | 0.88 |

So for 7 of the 40 questions, the chunk with the answer phrase was not among the 3 sent to the model.
Outputs: [evaluate.txt](results/evaluate.txt), [chunk_check.txt](results/chunk_check.txt).

### Experiment: hybrid search (not adopted)

Hybrid search combines keyword (BM25) and embedding rankings. The pass mark was written before the
run: at least 36 of 40 on top-3 chunk, and at least 38 of 40 on top-3 page.

| Measure | Dense (used by the app) | Hybrid |
| --- | --- | --- |
| Chunk, top 1 | 0.60 | 0.65 |
| Chunk, top 3 | 0.82 (33/40) | 0.85 (34/40) |
| Chunk, top 5 | 0.88 | 0.90 |
| Page, top 1 | 0.85 | 0.82 |
| Page, top 3 | 0.95 (38/40) | 0.95 (38/40) |
| Page, top 5 | 0.97 | 1.00 |

The chunk mark was not met, so the app keeps dense search. Details:
[hybrid_pass_mark.md](results/hybrid_pass_mark.md).

### Answer check

One run with `qwen2.5:7b` and dense search, on 19 questions: one answerable question from each of
the 11 pages, and all 8 out-of-scope questions. The answers were first marked by Claude, then
reviewed by me.

| Answerable questions (11) | Result |
| --- | --- |
| Correct | 9 |
| Grounded in the sources | 9 |
| Citations point to the right source | 9 |

| Out-of-scope questions (8) | Result |
| --- | --- |
| Said the sources do not contain the answer | 8 |
| Added facts from outside the sources | 0 |

The two failures:

- **Minimum EPC rating for domestic lettings:** the expected page was not in the top 3, and the
  model said it could not answer.
- **Who enforces the non-domestic standard:** the model guessed local authorities. The non-domestic
  guide says Local Weights and Measures Authorities.

This is a small sample from a single run, and the marking was not independent of AI. Full answers
and notes: [answer_check.md](results/answer_check.md).

### Answer check with the demo's model

The same 19 questions and the same retrieval, but the answers came from the free OpenRouter model
that the live demo uses by default (`baidu/ernie-5.5-flash-preview:free`), with a 1500-token cap
instead of 400. The marks were drafted by an AI assistant (Claude) and then reviewed by me.

| | `qwen2.5:7b` (Ollama) | Free OpenRouter model |
| --- | --- | --- |
| Answerable: correct (of 11) | 9 | 10 |
| Answerable: grounded in the sources | 9 | 11 |
| Answerable: citations point to the right source | 9 | 11 |
| Out of scope: said the sources do not contain the answer (of 8) | 8 | 8 |
| Out of scope: added facts from outside the sources | 0 | 0 |

The one failure was **who enforces the non-domestic standard**: the model said the sources do not
say, because the passage naming Local Weights and Measures Authorities was not among the 3 retrieved.
On the minimum rating for domestic lettings, this model gave E from the exemptions guidance, where
`qwen2.5:7b` refused.

Citations were marked as right when the answer mainly cited the correct guide. Two answers (furnished
holiday let; penalty for a non-dwelling) each had one sentence citing the wrong guide, and still
count as right; the notes in the report record this. A stricter rule would give 9 of 11.

With 11 answerable questions and one run each, the difference between the models is one or two
questions and should not be read as one model being better. Each model got a different token cap, the
marking was not independent of AI, and the live app may behave differently. Full answers and notes:
[answer_check_openrouter.md](results/answer_check_openrouter.md).

### Repeat the checks

```powershell
python -m ragdemo.evaluate --misses
python -m ragdemo.chunk_check
python -m ragdemo.chunk_check --mode hybrid
python -m ragdemo.evaluate --mode hybrid --misses
python -m ragdemo.answer_check --sample 30 --out results/answer_check_new.md
# the demo's model: needs OPENROUTER_API_KEY; stops at once if it is not set
python -m ragdemo.answer_check --backend openrouter --sample 30 --delay 10 --max-tokens 1500 --out results/answer_check_openrouter_new.md
```

`answer_check` takes at most one question per page, so `--sample 30` selects 11 here. Use a new
`--out` name so that an existing marked report is not overwritten.

## Known limits

- **Only web page text is included.** Linked PDFs are not, including the full domestic (116 pages)
  and non-domestic (71 pages) landlord guidance.
- **Tables are flattened** into separate lines, so the link between columns can be lost.
- **Pages date from 2015 to 2026**, and some content is out of date or describes proposals. For
  example, the domestic landlord guidance gives a minimum of EPC E, while the newer factsheet says
  the minimum will rise to EPC C from 1 October 2030.
- **Domestic and non-domestic rules are similar**, and search can return passages about the wrong one.
- **Scope:** the pages do not cover Scotland's private renting rules, and the app is not a full
  source on any topic.
- **Speed:** answers from the local model can be slow.

## Licence

The code is released under the [MIT licence](LICENSE). The GOV.UK pages it searches are not covered
by it: they are under the Open Government Licence v3.0 (see [Documents](#documents)).

## Tests

```powershell
ruff check .
pytest -q
```

The tests use stand-ins for the models, so they do not measure search or answer quality.

## Docker and CI

The GitHub Actions workflow (lint and tests) passed on commit `7a6b9fe` on 2026-12-08.

A second workflow (`docker.yml`) builds the image from the `Dockerfile` and checks that `GET /health`
returns a response. It passed on the same commit. It does not call `/ask`, so it does not show that
the container can answer questions: the image has no `data/`, and the check uses no model. I have
not run the container on my own computer. On pushes to `main`, the workflow also publishes the image
to GitHub Container Registry as `ghcr.io/warriorfahim/epc-guidance-rag`.

The image does not contain the data, so build the chunks and index first, then mount `data/`:

```powershell
docker build -t epc-guidance-rag .
docker run -p 127.0.0.1:8000:8000 -v "${PWD}/data:/app/data" epc-guidance-rag
```

Inside a container, `localhost` is not your computer, so the default Ollama address will not reach
an Ollama server running outside it. Set `OLLAMA_URL` to an address the container can reach.
Without a usable model, `/ask` is designed to return the sources with `llm_used` set to `false`.
