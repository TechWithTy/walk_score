import logging
from typing import Dict

from fastapi import APIRouter
from app.core.third_party_integrations.walk_score.api.score import router as score_router

logger = logging.getLogger(__name__)
router = APIRouter()

# Aggregate sub-routers
router.include_router(score_router)

