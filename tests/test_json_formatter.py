import json
import sys

import pytest

import json_formatter


def run_main(monkeypatch, *argv):
    monkeypatch.setattr(sys, "argv", ["json_formatter.py", *argv])
    json_formatter.main()


def test_format_json_str_pretty_and_sorted():
    raw = '{"b": 2, "a": 1}'
    out = json_formatter.format_json_str(raw)
    assert json.loads(out) == {"a": 1, "b": 2}
    assert out == '{\n    "a": 1,\n    "b": 2\n}'


def test_valid_json_file(tmp_path, capsys, monkeypatch):
    path = tmp_path / "ok.json"
    path.write_text('{"item":"SYNTH-ITEM-001","qty":3}', encoding="utf-8")
    run_main(monkeypatch, str(path))
    out = capsys.readouterr().out
    assert json.loads(out) == {"item": "SYNTH-ITEM-001", "qty": 3}
    assert '"item": "SYNTH-ITEM-001"' in out


def test_existing_invalid_json_file_is_caught(tmp_path, capsys, monkeypatch):
    path = tmp_path / "bad.json"
    path.write_text("{not-valid-json", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        run_main(monkeypatch, str(path))
    assert exc.value.code == 1
    out = capsys.readouterr().out
    assert "Invalid JSON in file" in out
    assert str(path) in out


def test_raw_json_string_when_file_missing(capsys, monkeypatch):
    run_main(monkeypatch, '{"ok": true, "id": "SYNTH-REC-001"}')
    out = capsys.readouterr().out
    assert json.loads(out) == {"ok": True, "id": "SYNTH-REC-001"}


def test_invalid_raw_json_string(capsys, monkeypatch):
    with pytest.raises(SystemExit) as exc:
        run_main(monkeypatch, "{not-json")
    assert exc.value.code == 1
    assert "Invalid JSON input:" in capsys.readouterr().out


def test_usage_when_no_argument(capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["json_formatter.py"])
    with pytest.raises(SystemExit) as exc:
        json_formatter.main()
    assert exc.value.code == 1
    assert "Usage:" in capsys.readouterr().out
