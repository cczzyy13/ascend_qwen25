from pydantic import BaseModel
from functools import lru_cache
import os

class Settings(BaseModel):
    mindie_base_url: str = os.getenv("MINDIE_BASE_URL", "http://127.0.0.1:1025")
    app_port: int = int(os.getenv("APP_PORT", "8080"))
    mock_mindie: bool = os.getenv("MOCK_MINDIE", "0") == "1"

@lru_cache
def get_settings() -> Settings:
    return Settings()

