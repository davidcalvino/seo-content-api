from app.services.openai_client import client
from app.config import settings
from app.models.metadata import MetadataRequest, MetadataResponse

async def generate_metadata(request: MetadataRequest) -> MetadataResponse:
    prompt = f"""
    Eres un experto SEO. Genera títulos y descripciones optimizadas para maximizar el CTR.
    Título del artículo: {request.article_title}
    Keyword Principal: {request.main_keyword}
    Extracto: {request.article_excerpt}
    
    Genera 3 a 5 variantes de meta títulos (máximo 60 caracteres) y 3 a 5 variantes de meta descripciones (máximo 160 caracteres).
    Asegúrate de incluir la keyword principal y usar lenguaje persuasivo.
    """
    
    response = await client.beta.chat.completions.parse(
        model=settings.azure_openai_deployment_name,
        messages=[
            {"role": "system", "content": "You are a hyper-optimized SEO specialist."},
            {"role": "user", "content": prompt}
        ],
        response_format=MetadataResponse,
    )
    
    return response.choices[0].message.parsed
