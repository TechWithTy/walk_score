from typing import Any, Dict
from unittest.mock import patch, MagicMock

import pytest

from app.core.third_party_integrations.walk_score.client import WalkScoreClient


def _mock_response(json_data: Dict[str, Any], status_code: int = 200):
    mock_resp = MagicMock()
    mock_resp.status_code = status_code
    mock_resp.json.return_value = json_data
    mock_resp.raise_for_status.side_effect = None if status_code < 400 else Exception("HTTP Error")
    return mock_resp


@patch("app.core.third_party_integrations.walk_score.client.requests.get")
def test_get_scores_success(mock_get):
    mock_get.return_value = _mock_response({"walkscore": 90, "description": "Walker's Paradise"}, 200)

    client = WalkScoreClient(api_key="test-api-key")
    data = client.get_scores(
        address="1119 8th Avenue Seattle WA 98101",
        lat=47.6085,
        lon=-122.3295,
        transit=True,
        bike=True,
    )

    assert data["walkscore"] == 90
    assert mock_get.call_count == 1
    args, kwargs = mock_get.call_args
    assert args[0] == WalkScoreClient.BASE_URL
    # Ensure API key and params passed
    assert kwargs["params"]["wsapikey"] == "test-api-key"
    assert kwargs["params"]["address"].startswith("1119 8th Avenue")


def test_client_health_with_env(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("WALKSCORE_API_KEY", "env-key")
    c = WalkScoreClient()
    assert c.health() is True


def test_client_missing_api_key(monkeypatch: pytest.MonkeyPatch):
    # Remove all possible envs
    for var in ("WALK_SCORE_API_KEY", "WALKSCORE_API_KEY", "WSAPIKEY"):
        monkeypatch.delenv(var, raising=False)

    c = WalkScoreClient(api_key=None)
    with pytest.raises(ValueError):
        c.get_scores(address="addr", lat=0.0, lon=0.0)
