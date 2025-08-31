from unittest.mock import patch

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.third_party_integrations.walk_score.api.score import router as score_router


def create_app() -> TestClient:
    app = FastAPI()
    app.include_router(score_router)
    return TestClient(app)


@patch("app.core.third_party_integrations.walk_score.client.requests.get")
def test_get_walk_scores_endpoint_success(mock_get):
    mock_get.return_value.json.return_value = {"walkscore": 88, "description": "Very Walkable"}
    mock_get.return_value.status_code = 200
    mock_get.return_value.raise_for_status.side_effect = None

    client = create_app()

    resp = client.get(
        "/walk-score/score",
        params={
            "address": "1119 8th Avenue Seattle WA 98101",
            "lat": 47.6085,
            "lon": -122.3295,
            "transit": True,
            "bike": True,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["walkscore"] == 88


@patch("app.core.third_party_integrations.walk_score.client.requests.get")
def test_get_walk_scores_endpoint_http_error(mock_get):
    # Simulate HTTP error from upstream
    class _E(Exception):
        pass

    def raise_err():
        raise _E("boom")

    mock_get.return_value.raise_for_status.side_effect = raise_err

    client = create_app()

    resp = client.get(
        "/walk-score/score",
        params={
            "address": "addr",
            "lat": 0.0,
            "lon": 0.0,
        },
    )
    # Our route transforms unknown exceptions into 500
    assert resp.status_code in (500, 502)
