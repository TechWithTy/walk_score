import logging
from typing import Any, Dict, Optional
import requests
from app.core.third_party_integrations.walk_score.config import settings

logger = logging.getLogger(__name__)

class WalkScoreAPIBase:
    def __init__(self, session: Optional[requests.Session] = None):
        self.session = session or requests.Session()
        self.base_url = settings.WALK_SCORE_BASE_URL
        self.api_key = settings.WALK_SCORE_API_KEY

    def _base_params(self) -> Dict[str, Any]:
        return {"wsapikey": self.api_key}

    def get(self, path: str, params: Dict[str, Any]) -> requests.Response:
        url = f"{self.base_url}{path}"
        merged = {**self._base_params(), **params}
        resp = self.session.get(url, params=merged, timeout=20)
        resp.raise_for_status()
        return resp