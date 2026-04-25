from app.services.openai_client import client
from app.config import settings
from app.models.faqs import FAQRequest, FAQResponse

async def extract_faqs(request: FAQRequest) -> FAQResponse:
    prompt = f"""
    Eres un experto en SEO. Extrae o genera un máximo de {request.max_questions} preguntas frecuentes (FAQs) relevantes a partir del siguiente contenido de artículo.
    Las respuestas deben ser concisas y útiles, de 50 a 150 palabras.
    
    Contenido:
    {request.article_content}
    
    Genera además el JSON-LD schema (FAQPage) válido para usar en rich snippets basado en esas mismas preguntas y respuestas.
    """
    
    response = await client.beta.chat.completions.parse(
        model=settings.azure_openai_deployment_name,
        messages=[
            {"role": "system", "content": "You are an expert schema markup generator and SEO editor."},
            {"role": "user", "content": prompt}
        ],
        response_format=FAQResponse,
    )
    
    return response.choices[0].message.parsed
