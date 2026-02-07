from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from app.config import settings
from app.utils.logger import app_logger
import os

class VectorMemory:
    def __init__(self):
        self.index_path = "storage/vector_memory"
        self.vector_store = None
        self._initialized = False
        
        if not settings.is_ai_enabled:
            app_logger.warning("AI is disabled (missing OPENAI_API_KEY). VectorMemory will not be initialized.")
            return

        try:
            self.embeddings = OpenAIEmbeddings(api_key=settings.OPENAI_API_KEY)
            self._load_or_create()
            self._initialized = True
        except Exception as e:
            app_logger.error(f"Failed to initialize VectorMemory: {e}. AI features will be limited until fixed.")

    def _load_or_create(self):
        if os.path.exists(self.index_path):
            try:
                self.vector_store = FAISS.load_local(
                    self.index_path, 
                    self.embeddings,
                    allow_dangerous_deserialization=True
                )
                app_logger.info("Loaded existing vector memory index")
            except Exception as e:
                app_logger.warning(f"Failed to load vector memory: {e}. Creating new index.")
                self._create_new()
        else:
            self._create_new()

    def _create_new(self):
        try:
            # Create a dummy index to start with
            self.vector_store = FAISS.from_texts(["Initial memory"], self.embeddings)
            app_logger.info("Created new vector memory index")
        except Exception as e:
            app_logger.error(f"Error creating new vector memory index: {e}")
            raise e

    def add_memory(self, text: str, metadata: dict = None):
        if not self._initialized or not self.vector_store:
            app_logger.warning("VectorMemory not initialized. Skipping add_memory.")
            return

        self.vector_store.add_texts([text], metadatas=[metadata] if metadata else None)
        self.vector_store.save_local(self.index_path)
        app_logger.info(f"Added memory: {text[:50]}...")

    def search_memory(self, query: str, k: int = 3):
        if not self._initialized or not self.vector_store:
            app_logger.warning("VectorMemory not initialized. Returning empty search results.")
            return []

        try:
            results = self.vector_store.similarity_search(query, k=k)
            return [doc.page_content for doc in results]
        except Exception as e:
            app_logger.error(f"Error searching vector memory: {e}")
            return []

vector_memory = VectorMemory()
