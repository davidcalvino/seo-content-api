from app.services.openai_client import client
from app.config import settings
from app.models.keywords import KeywordRequest, KeywordResponse

async def generate_keywords(request: KeywordRequest) -> KeywordResponse:
    prompt = f"""
    Eres un experto en SEO. Analiza el siguiente tema y genera información relacionada de alto valor.
    Tema: {request.topic}
    Industria: {request.industry}
    Idioma: {request.language}
    
    Genera keywords semilla, keywords de cola larga, preguntas habituales que hace la gente, y clasifica la intención general.
    """
    
    response = await client.beta.chat.completions.parse(
        model=settings.azure_openai_deployment_name,
        messages=[
            {"role": "system", "content": "You are a specialized SEO assistant. Always respond accurately using the specified schema."},
            {"role": "user", "content": prompt}
        ],
        response_format=KeywordResponse,
    )
    
    return response.choices[0].message.parsed
