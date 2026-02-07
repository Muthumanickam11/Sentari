from langchain_openai import OpenAIEmbeddings
from app.config import settings
from app.utils.logger import app_logger

class EmbeddingSystem:
    def __init__(self):
        self._initialized = False
        self.embeddings = None
        
        try:
            if settings.OPENAI_API_KEY and "your-openai-api-key" not in settings.OPENAI_API_KEY:
                self.embeddings = OpenAIEmbeddings(
                    api_key=settings.OPENAI_API_KEY,
                    model=settings.EMBEDDING_MODEL
                )
                self._initialized = True
                app_logger.info(f"Initialized EmbeddingSystem with model: {settings.EMBEDDING_MODEL}")
            else:
                app_logger.warning("OPENAI_API_KEY not found. EmbeddingSystem will be disabled.")
        except Exception as e:
            app_logger.error(f"Error initializing EmbeddingSystem: {e}")

    def embed_query(self, text: str):
        if not self._initialized:
            app_logger.warning("EmbeddingSystem not initialized. Returning empty embedding.")
            return []
        return self.embeddings.embed_query(text)

    def embed_documents(self, texts: list[str]):
        if not self._initialized:
            app_logger.warning("EmbeddingSystem not initialized. Returning empty list.")
            return []
        return self.embeddings.embed_documents(texts)

embedding_system = EmbeddingSystem()
