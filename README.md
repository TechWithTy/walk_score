
# Walk Score

Integration for walkability, transit, and bikeability scores.

## Overview
- Score endpoints with typed requests/responses
- FastAPI-ready routes and proxy helpers
- Consistent SDK interface with other integrations

## Environment Variables
- WALK_SCORE_BASE_URL (required)
- WALK_SCORE_API_KEY (required by provider)
- WALK_SCORE_TIMEOUT (default: 15)

Example .env:
WALK_SCORE_BASE_URL=https://api.walkscore.com
WALK_SCORE_API_KEY=your_api_key
WALK_SCORE_TIMEOUT=15

## Endpoints (examples)
- GET /walk-score/health
- GET /walk-score/score?lat=...&lng=...

## Project Structure
- api/: base, requests, responses, exceptions, routes
- client.py: high-level client wrapper
- config.py: configuration and environment variables
- pyproject.toml: package metadata
