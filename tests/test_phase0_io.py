from pathlib import Path

import pytest

from dsense.io import DatasetMeta, load_all, summarize


def test_summarize(tmp_path):
    p = tmp_path / "s.dat"
    p.write_text("1 2 3\n4 5 6\n", encoding="utf-8")
    s = summarize(p)
    assert s["n_lines"] == 2
    assert s["tokens"] == [3, 3]


def test_load_all_missing(tmp_path):
    ok, failed = load_all([tmp_path / "missing.dat"])
    assert ok == {}
    assert failed == [("missing.dat", "FileNotFoundError")]


def test_meta_bad_kind():
    with pytest.raises(ValueError):
        DatasetMeta(name="x", path=Path("x"), n_rows=1, n_cols=1, kind="?")
