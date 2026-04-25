from fastapi import FastAPI
from app.routers import keywords, articles, metadata, faqs, social

app = FastAPI(
    title="SEO Content API",
    description="API for automated generation of SEO-optimized content utilizing Azure OpenAI models.",
    version="1.0.0",
)

# Register routers
app.include_router(keywords.router, prefix="/api/keywords", tags=["Keywords"])
app.include_router(articles.router, prefix="/api/articles", tags=["Articles"])
app.include_router(metadata.router, prefix="/api/metadata", tags=["Metadata"])
app.include_router(faqs.router, prefix="/api/faqs", tags=["FAQs"])
app.include_router(social.router, prefix="/api/social", tags=["Social Summaries"])

@app.get("/", tags=["Healthcheck"])
async def root():
    return {"message": "SEO Content API is running. Check /docs for interactive documentation."}
