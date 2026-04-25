from openai import AsyncAzureOpenAI
from app.config import settings

# Instancia centralizada del cliente asíncrono
client = AsyncAzureOpenAI(
    api_key=settings.azure_openai_api_key,
    azure_endpoint=settings.azure_openai_endpoint,
    api_version=settings.openai_api_version,
)
