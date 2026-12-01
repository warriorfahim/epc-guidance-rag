"""Streamlit interface: search, answer and show sources."""
import os
import sys
from pathlib import Path

import streamlit as st

# Lets the app import ragdemo where the package is not installed (Streamlit Community Cloud).
sys.path.insert(0, str(Path(__file__).parent / "src"))

from ragdemo.answer import answer
from ragdemo.bootstrap import ensure_data
from ragdemo.llm import BACKENDS, make_generate
from ragdemo.retrieve import Retriever

st.title("EPC guidance search")
st.caption("Searches selected GOV.UK pages on Energy Performance Certificates (EPCs) and "
           "minimum energy efficiency standards. Check answers against the sources.")
st.caption("Contains public sector information licensed under the Open Government Licence v3.0.")
st.warning("Demo only, not legal or professional advice; check the current GOV.UK guidance.")

default_backend = os.environ.get("LLM_BACKEND", "ollama").lower()
if os.environ.get("PUBLIC_DEMO") == "1":
    backend = "openrouter"
    st.info("Personal project. Your question and passages from the GOV.UK pages are sent "
            "to a third-party AI service (OpenRouter), so don't enter personal information.")
else:
    backend = st.sidebar.selectbox(
        "LLM backend",
        BACKENDS,
        index=BACKENDS.index(default_backend) if default_backend in BACKENDS else 0,
        help="ollama runs locally. openrouter and hf send the question and passages to a third party.",
    )


@st.cache_resource(show_spinner="Starting up: loading the search index. On a new host this also "
                                "downloads the GOV.UK pages and builds the index, which can take "
                                "a few minutes.")
def get_retriever() -> Retriever:
    ensure_data()  # does nothing when data/chunks.jsonl and data/index.faiss already exist
    return Retriever()


question = st.text_input("Ask a question about EPCs or minimum energy efficiency standards",
                         max_chars=500)
if question:
    try:
        retriever = get_retriever()
    except Exception as exc:  # noqa: BLE001 - show any set-up failure in the UI
        st.error(f"Could not prepare the search index: {exc}")
        st.stop()
    hits = retriever.search(question, k=3)
    st.subheader("Answer")
    try:
        cap = 1500 if backend == "openrouter" else 400  # higher: OpenRouter reasoning tokens count towards the cap
        st.write(answer(question, hits, make_generate(backend, max_tokens=cap)))
    except Exception as exc:  # noqa: BLE001 - show any backend failure in the UI
        st.error(f"Could not get an answer from the LLM: {exc}")
    st.subheader("Sources")
    for i, h in enumerate(hits, start=1):
        with st.expander(f"[{i}] {h['source']} (score {h['score']:.2f})"):
            st.write(h["text"])
