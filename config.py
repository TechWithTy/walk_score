from pydantic_settings import BaseSettings, SettingsConfigDict

class WalkScoreSettings(BaseSettings):
    WALK_SCORE_API_KEY: str
    WALK_SCORE_BASE_URL: str = "https://api.walkscore.com"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="", extra="ignore")

settings = WalkScoreSettings()