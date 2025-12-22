from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "Agentic Post Discharge Care"
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4.1-mini"

    MONGO_URI: Optional[str] = "mongodb://localhost:27017"
    MONGO_DB: Optional[str] = "post_discharge"

    QDRANT_URL: Optional[str] = "http://localhost:6333"
    QDRANT_COLLECTION: str = "patient_memory"

    NEO4J_URI: Optional[str] = None
    NEO4J_USER: Optional[str] = None
    NEO4J_PASSWORD: Optional[str] = None

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()
