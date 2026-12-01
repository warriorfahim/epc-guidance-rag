"""Build the chunks and index when they are missing, for hosts that do not have the ignored data/ files."""
from pathlib import Path

from . import index, ingest
from .fetch import fetch, read_paths


def ensure_data(data_dir: str = "data") -> bool:
    """Make sure chunks.jsonl and index.faiss exist in data_dir; return True if they had to be built.

    Downloads the pages listed in sources.txt (only if raw/ does not already hold them all), then
    chunks and indexes them. A partial download raises an error instead of building an index over
    fewer pages than were listed.
    """
    folder = Path(data_dir)
    chunks, faiss_index = folder / "chunks.jsonl", folder / "index.faiss"
    if chunks.exists() and faiss_index.exists():
        return False
    sources, raw = folder / "sources.txt", folder / "raw"
    if not sources.exists():
        raise FileNotFoundError(f"{sources} not found, so the pages to download are unknown.")
    wanted = len(read_paths(sources))
    if len(list(raw.glob("*.txt"))) < wanted:
        fetch(sources, raw)
        saved = len(list(raw.glob("*.txt")))
        if saved < wanted:
            raise RuntimeError(f"Only {saved} of {wanted} pages could be downloaded from GOV.UK. "
                               "Try again later.")
    ingest.main(str(raw), str(chunks))
    index.main(str(chunks), str(faiss_index))
    return True
