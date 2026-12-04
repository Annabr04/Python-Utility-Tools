import sys

import pytest

import file_reader


def test_read_below_cap(tmp_path):
    path = tmp_path / "below.txt"
    path.write_text("synthetic note 001\n", encoding="utf-8")
    assert file_reader.read_text_file(path) == "synthetic note 001\n"


def test_read_at_cap(tmp_path):
    path = tmp_path / "at-cap.txt"
    payload = b"A" * file_reader.MAX_FILE_BYTES
    path.write_bytes(payload)
    text = file_reader.read_text_file(path)
    assert text.encode("ascii") == payload


def test_read_above_cap(tmp_path):
    path = tmp_path / "above-cap.txt"
    path.write_bytes(b"B" * (file_reader.MAX_FILE_BYTES + 1))
    with pytest.raises(file_reader.FileTooLargeError) as exc:
        file_reader.read_text_file(path)
    message = str(exc.value)
    assert "too large" in message.lower()
    assert str(file_reader.MAX_FILE_BYTES) in message
    assert str(file_reader.MAX_FILE_BYTES + 1) in message


def test_main_above_cap_exits(tmp_path, capsys, monkeypatch):
    path = tmp_path / "above-cap.txt"
    path.write_bytes(b"B" * (file_reader.MAX_FILE_BYTES + 1))
    monkeypatch.setattr(sys, "argv", ["file_reader.py", str(path)])
    with pytest.raises(SystemExit) as exc:
        file_reader.main()
    assert exc.value.code == 1
    assert "too large" in capsys.readouterr().out.lower()


def test_main_missing_file(tmp_path, capsys, monkeypatch):
    missing = tmp_path / "no-such-file.txt"
    monkeypatch.setattr(sys, "argv", ["file_reader.py", str(missing)])
    with pytest.raises(SystemExit) as exc:
        file_reader.main()
    assert exc.value.code == 1
    assert "File not found:" in capsys.readouterr().out


def test_main_prints_text(tmp_path, capsys, monkeypatch):
    path = tmp_path / "note.txt"
    path.write_text("synthetic note 002", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["file_reader.py", str(path)])
    file_reader.main()
    assert "synthetic note 002" in capsys.readouterr().out
