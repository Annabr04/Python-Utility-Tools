import json
import sys

import pytest
import requests

import api_get_post


class FakeResponse:
    def __init__(self, status_code=200, payload=None, text=""):
        self.status_code = status_code
        self._payload = payload
        self.text = text

    def json(self):
        if self._payload is None:
            raise ValueError("no json")
        return self._payload


def run_main(monkeypatch, *argv):
    monkeypatch.setattr(sys, "argv", ["api_get_post.py", *argv])
    api_get_post.main()


def test_get_passes_default_timeout(monkeypatch, capsys):
    called = {}

    def fake_get(url, timeout=None):
        called["url"] = url
        called["timeout"] = timeout
        return FakeResponse(payload={"item": "SYNTH-ITEM-001"})

    monkeypatch.setattr(api_get_post.requests, "get", fake_get)
    run_main(monkeypatch, "GET", "https://example.test/api/items")
    assert called["url"] == "https://example.test/api/items"
    assert called["timeout"] == api_get_post.DEFAULT_TIMEOUT
    assert called["timeout"] == 10
    out = capsys.readouterr().out
    assert "Status: 200" in out
    assert "SYNTH-ITEM-001" in out


def test_post_passes_default_timeout_and_body(monkeypatch, capsys):
    called = {}

    def fake_post(url, json=None, timeout=None):
        called["url"] = url
        called["json"] = json
        called["timeout"] = timeout
        return FakeResponse(status_code=201, payload={"accepted": True})

    monkeypatch.setattr(api_get_post.requests, "post", fake_post)
    body = '{"sku":"SYNTH-SKU-001","qty":2}'
    run_main(monkeypatch, "POST", "https://example.test/api/items", body)
    assert called["url"] == "https://example.test/api/items"
    assert called["json"] == {"sku": "SYNTH-SKU-001", "qty": 2}
    assert called["timeout"] == api_get_post.DEFAULT_TIMEOUT
    out = capsys.readouterr().out
    assert "Status: 201" in out
    assert "true" in out.lower() or '"accepted"' in out


def test_timeout_is_surfaced(monkeypatch, capsys):
    def fake_get(url, timeout=None):
        raise requests.Timeout("synthetic timeout")

    monkeypatch.setattr(api_get_post.requests, "get", fake_get)
    with pytest.raises(SystemExit) as exc:
        run_main(monkeypatch, "GET", "https://example.test/api/slow")
    assert exc.value.code == 1
    assert "Request failed:" in capsys.readouterr().out


def test_invalid_post_body(capsys, monkeypatch):
    with pytest.raises(SystemExit) as exc:
        run_main(monkeypatch, "POST", "https://example.test/api/items", "{bad")
    assert exc.value.code == 1
    assert "Invalid JSON body:" in capsys.readouterr().out


def test_unsupported_method(capsys, monkeypatch):
    with pytest.raises(SystemExit) as exc:
        run_main(monkeypatch, "DELETE", "https://example.test/api/items")
    assert exc.value.code == 1
    assert "Unsupported method" in capsys.readouterr().out


def test_send_request_forwards_timeout(monkeypatch):
    seen = {}

    def fake_get(url, timeout=None):
        seen["timeout"] = timeout
        return FakeResponse(payload={})

    monkeypatch.setattr(api_get_post.requests, "get", fake_get)
    api_get_post.send_request("GET", "https://example.test/x", timeout=7)
    assert seen["timeout"] == 7
