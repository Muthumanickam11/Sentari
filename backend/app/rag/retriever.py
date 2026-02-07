from app.config import settings
from app.utils.logger import app_logger

class Retriever:
    def __init__(self):
        self._pinecone_active = bool(settings.PINECONE_API_KEY)
        if self._pinecone_active:
            app_logger.info("Retriever: Pinecone integration detected.")
        else:
            app_logger.warning("Retriever: Pinecone NOT configured. Using fallback context.")

    async def get_relevant_context(self, query: str) -> str:
        if self._pinecone_active:
            # Future: Pinecone search logic
            return "Context from Pinecone (Placeholder)"
        return "Local knowledge context (Placeholder)"

retriever = Retriever()
