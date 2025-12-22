from openai import AsyncOpenAI
from backend.config.settings import settings

client = AsyncOpenAI(
    api_key=settings.OPENAI_API_KEY
)
