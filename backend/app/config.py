from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    # API Keys
    OPENAI_API_KEY: str = "your-openai-api-key"
    PINECONE_API_KEY: Optional[str] = "your-pinecone-api-key"
    PINECONE_ENVIRONMENT: Optional[str] = None
    PINECONE_INDEX_NAME: str = "nalam-index"
    
    # Model Configs
    LLM_MODEL: str = "gpt-4-turbo-preview"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # App Settings
    APP_NAME: str = "Nalam AI Backend"
    DEBUG: bool = True
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    def check_keys(self):
        """Checks and reports the status of required API keys."""
        missing = []
        if not self.OPENAI_API_KEY or "your-openai-api-key" in self.OPENAI_API_KEY:
            missing.append("OPENAI_API_KEY")
        
        # Pinecone is optional for now
        pinecone_status = "Configured" if self.PINECONE_API_KEY else "Not Configured"
        
        return {
            "missing_required": missing,
            "pinecone_optional": pinecone_status
        }
        
    @property
    def is_ai_enabled(self) -> bool:
        """Returns True if OpenAI API key is properly configured."""
        return bool(self.OPENAI_API_KEY) and self.OPENAI_API_KEY != "your-openai-api-key"

settings = Settings()
