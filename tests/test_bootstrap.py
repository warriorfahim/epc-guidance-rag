import pytest

from ragdemo import bootstrap


def _setup(tmp_path, n_sources=2):
    (tmp_path / "sources.txt").write_text(
        "".join(f"/guidance/page-{i}  # page {i}\n" for i in range(n_sources)), encoding="utf-8")
    return tmp_path


def _patch(monkeypatch, pages_saved, calls):
    def fake_fetch(sources, raw):
        calls.append("fetch")
        raw.mkdir(parents=True, exist_ok=True)
        for i in range(pages_saved):
            (raw / f"page-{i}.txt").write_text("words " * 5, encoding="utf-8")

    monkeypatch.setattr(bootstrap, "fetch", fake_fetch)
    monkeypatch.setattr(bootstrap.ingest, "main", lambda raw, out: calls.append("ingest"))
    monkeypatch.setattr(bootstrap.index, "main", lambda chunks, idx: calls.append("index"))


def test_nothing_to_do_when_files_exist(tmp_path, monkeypatch):
    calls = []
    _patch(monkeypatch, 2, calls)
    folder = _setup(tmp_path)
    (folder / "chunks.jsonl").write_text("{}\n", encoding="utf-8")
    (folder / "index.faiss").write_bytes(b"x")
    assert bootstrap.ensure_data(str(folder)) is False
    assert calls == []


def test_builds_in_order_when_missing(tmp_path, monkeypatch):
    calls = []
    _patch(monkeypatch, 2, calls)
    assert bootstrap.ensure_data(str(_setup(tmp_path))) is True
    assert calls == ["fetch", "ingest", "index"]


def test_skips_download_when_raw_pages_are_there(tmp_path, monkeypatch):
    calls = []
    _patch(monkeypatch, 2, calls)
    folder = _setup(tmp_path)
    (folder / "raw").mkdir()
    for i in range(2):
        (folder / "raw" / f"page-{i}.txt").write_text("words", encoding="utf-8")
    bootstrap.ensure_data(str(folder))
    assert calls == ["ingest", "index"]


def test_partial_download_stops_before_indexing(tmp_path, monkeypatch):
    calls = []
    _patch(monkeypatch, 1, calls)
    with pytest.raises(RuntimeError, match="1 of 2"):
        bootstrap.ensure_data(str(_setup(tmp_path)))
    assert calls == ["fetch"]


def test_missing_sources_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        bootstrap.ensure_data(str(tmp_path))
