from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Indian Law Learning Platform AI Service"
    API_V1_STR: str = "/api/v1"
    
    # AI Keys
    OPENAI_API_KEY: str = ""
    PINECONE_API_KEY: str | None = None
    QDRANT_URL: str | None = None
    
    class Config:
        env_file = ".env"

settings = Settings()
