"""Shared fixtures. Network is blocked unless a test patches the caller."""

import pytest
import requests


@pytest.fixture(autouse=True)
def block_live_network(monkeypatch):
    """Prevent accidental live HTTP in this suite."""

    def _blocked(*args, **kwargs):
        raise RuntimeError("Live network is not allowed in tests")

    monkeypatch.setattr(requests, "get", _blocked)
    monkeypatch.setattr(requests, "post", _blocked)
    monkeypatch.setattr(requests, "request", _blocked)
    monkeypatch.setattr(requests.sessions.Session, "request", _blocked)
