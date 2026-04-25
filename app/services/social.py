from app.services.openai_client import client
from app.config import settings
from app.models.social import SocialRequest, SocialResponse

async def generate_social_summaries(request: SocialRequest) -> SocialResponse:
    target_platforms_str = ", ".join(request.target_platforms)
    prompt = f"""
    Eres un community manager y copywriter experto.
    Genera contenido para las siguientes plataformas sociales: {target_platforms_str}.
    
    Asegúrate de:
    - Twitter: máximo 280 caracteres, incluir hashtags.
    - LinkedIn: Tono profesional y corporativo.
    - Instagram: Tono visual/atractivo, adaptado a la plataforma.
    - Facebook: Tono conversacional y amistoso.
    
    Título del artículo: {request.article_title}
    Resumen/Contenido: {request.article_content}
    """
    
    response = await client.beta.chat.completions.parse(
        model=settings.azure_openai_deployment_name,
        messages=[
            {"role": "system", "content": "You are a professional social media manager and SEO copywriter."},
            {"role": "user", "content": prompt}
        ],
        response_format=SocialResponse,
    )
    
    return response.choices[0].message.parsed
