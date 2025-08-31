import os
import types
import pytest

@pytest.fixture(autouse=True)
def walkscore_env(monkeypatch: pytest.MonkeyPatch):
    # Ensure both legacy and new env names are set for compatibility
    monkeypatch.setenv("WALK_SCORE_API_KEY", "test-api-key")
    monkeypatch.setenv("WALKSCORE_API_KEY", "test-api-key")
    monkeypatch.setenv("WSAPIKEY", "test-api-key")
    monkeypatch.setenv("WALK_SCORE_BASE_URL", "https://api.walkscore.com")
    yield
