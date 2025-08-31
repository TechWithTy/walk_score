class WalkScoreError(Exception):
    """Base exception for Walk Score integration."""
 
 
class WalkScoreConfigError(WalkScoreError):
    """Raised when configuration (API key, base URL) is invalid or missing."""
 
 
class WalkScoreHTTPError(WalkScoreError):
    """Raised when HTTP requests to Walk Score API fail."""
    def __init__(self, status_code: int, detail: str = ""):
        super().__init__(f"HTTP {status_code}: {detail}")
        self.status_code = status_code
        self.detail = detail