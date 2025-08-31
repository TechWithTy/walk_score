import os
from typing import Optional, Dict, Any

import requests


class WalkScoreClient:
    """
    Minimal Walk Score API client.
    Docs: https://www.walkscore.com/professional/api.php

    Example:
        client = WalkScoreClient(api_key="...")
        data = client.get_scores(
            address="1119 8th Avenue Seattle WA 98101",
            lat=47.6085,
            lon=-122.3295,
            transit=True,
            bike=True,
        )
    """

    BASE_URL = "https://api.walkscore.com/score"

    def __init__(self, api_key: Optional[str] = None, timeout: float = 10.0):
        self.api_key = api_key or self._resolve_api_key()
        self.timeout = timeout
        # Allow overriding the endpoint via base URL config
        resolved = self._resolve_base_url()
        if resolved:
            # Accept either full endpoint or base, normalize to /score endpoint
            self.BASE_URL = resolved

    def health(self) -> bool:
        """Simple health check that validates configuration presence."""
        return self.api_key is not None and len(self.api_key) > 0

    def get_scores(
        self,
        *,
        address: str,
        lat: float,
        lon: float,
        transit: bool = True,
        bike: bool = True,
        format: str = "json",
    ) -> Dict[str, Any]:
        if not self.health():
            raise ValueError("WalkScoreClient is not configured with an API key")

        params = {
            "format": format,
            "address": address,
            "lat": lat,
            "lon": lon,
            "wsapikey": self.api_key,
        }
        if transit:
            params["transit"] = 1
        if bike:
            params["bike"] = 1

        resp = requests.get(self.BASE_URL, params=params, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    # Internal helpers
    def _resolve_api_key(self) -> Optional[str]:
        # Prefer new unified var, then legacy names, then config.settings if available
        key = (
            os.getenv("WALK_SCORE_API_KEY")
            or os.getenv("WALKSCORE_API_KEY")
            or os.getenv("WSAPIKEY")
        )
        if key:
            return key
        try:
            from app.core.third_party_integrations.walk_score.config import settings

            return getattr(settings, "WALK_SCORE_API_KEY", None)
        except Exception:
            return None

    def _resolve_base_url(self) -> Optional[str]:
        # If a base URL is configured, normalize to include the /score endpoint
        base = os.getenv("WALK_SCORE_BASE_URL")
        if not base:
            try:
                from app.core.third_party_integrations.walk_score.config import settings

                base = getattr(settings, "WALK_SCORE_BASE_URL", None)
            except Exception:
                base = None
        if not base:
            return None
        base = base.rstrip("/")
        if base.endswith("/score"):
            return base
        return f"{base}/score"