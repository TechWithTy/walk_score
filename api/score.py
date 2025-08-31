import logging
from typing import Dict

from fastapi import APIRouter, HTTPException, Query
import requests

from app.core.third_party_integrations.walk_score.client import WalkScoreClient

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/walk-score", tags=["walk_score-score"])


# Utility

def get_scores_util(address: str, lat: float, lon: float, transit: bool, bike: bool) -> Dict:
    client = WalkScoreClient()
    return client.get_scores(address=address, lat=lat, lon=lon, transit=transit, bike=bike)


# # Routes
# @router.get("/score")
# async def get_walk_scores(
#     address: str = Query(..., description="Street address"),
#     lat: float = Query(..., description="Latitude"),
#     lon: float = Query(..., description="Longitude"),
#     transit: bool = Query(True),
#     bike: bool = Query(True),
# ) -> Dict:
#     try:
#         return get_scores_util(address=address, lat=lat, lon=lon, transit=transit, bike=bike)
#     except requests.HTTPError as e:
#         status = e.response.status_code if getattr(e, "response", None) else 502
#         detail = e.response.text if getattr(e, "response", None) else str(e)
#         raise HTTPException(status_code=status, detail=detail)
#     except Exception:
#         logger.exception("Walk Score request failed")
#         raise HTTPException(status_code=500, detail="Internal server error")
