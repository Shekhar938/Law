from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes import router as ai_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="AI Service for the Indian Law Learning Platform (RAG based)",
    version="1.0.0"
)

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Update for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(ai_router, prefix="/api/ai", tags=["AI Tutor"])

@app.get("/health")
def health_check():
    return {"status": "healthy"}
