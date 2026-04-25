from app.services.openai_client import client
from app.config import settings
from app.models.articles import ArticleRequest, ArticleResponse

async def generate_article(request: ArticleRequest) -> ArticleResponse:
    prompt = f"""
    Eres un redactor SEO experto.
    Escribe un artículo con la siguiente estructura y formato.
    Palabra clave principal: {request.main_keyword}
    Palabras clave secundarias: {', '.join(request.secondary_keywords)}
    Cantidad aproximada de palabras: {request.word_count}
    Tono: {request.tone}
    
    Asegúrate de incluir una densidad natural de las palabras clave, estructurar con H2 y H3 jerárquicos y añadir llamados a la acción claros.
    """
    
    response = await client.beta.chat.completions.parse(
        model=settings.azure_openai_deployment_name,
        messages=[
            {"role": "system", "content": "You are an expert SEO article writer. Provide output structured neatly using the schema provided."},
            {"role": "user", "content": prompt}
        ],
        response_format=ArticleResponse,
    )
    
    return response.choices[0].message.parsed
