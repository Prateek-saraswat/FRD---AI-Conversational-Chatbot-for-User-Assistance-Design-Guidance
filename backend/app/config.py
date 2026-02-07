"""Configuration settings for the chatbot application."""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    app_name: str = "AI Conversational Chatbot"
    debug: bool = True
    secret_key: str = "your-secret-key-change-in-production"
    
    # Database
    database_url: str = "postgresql+asyncpg://chatbot:chatbot@localhost:5432/chatbot_db"
    database_url_sync: str = "postgresql://chatbot:chatbot@localhost:5432/chatbot_db"
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # LLM Configuration
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    huggingface_token: str = ""
    
    # LLaMA Model
    llama_model_path: str = "./models/llama-2-7b-chat.gguf"
    llama_n_ctx: int = 2048
    llama_n_gpu_layers: int = 0
    
    # Vector Database (Weaviate)
    weaviate_url: str = "http://localhost:8080"
    weaviate_api_key: str = ""
    
    # Pinecone
    pinecone_api_key: str = ""
    pinecone_environment: str = ""
    pinecone_index_name: str = "chatbot-knowledge"
    
    # Elasticsearch
    elasticsearch_url: str = "http://localhost:9200"
    
    # Voice Processing
    whisper_model_size: str = "base"
    edge_tts_voice: str = "en-US-AriaNeural"
    
    # Session
    session_secret: str = "your-session-secret"
    session_expire_minutes: int = 60 * 24  # 24 hours
    
    # Logging
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


settings = get_settings()
