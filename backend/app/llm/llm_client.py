from typing import List, Dict, Any, Optional
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from app.config import settings
from app.utils.logger import app_logger

class LLMClient:
    def __init__(self, model_name: str = settings.LLM_MODEL):
        self.api_key = settings.OPENAI_API_KEY
        self.llm = ChatOpenAI(
            api_key=self.api_key,
            model=model_name,
            temperature=0.7
        )
        app_logger.info(f"Initialized LLMClient with model: {model_name}")
        if not self.api_key or self.api_key == "your-openai-api-key":
            app_logger.warning("OPENAI_API_KEY is not set. LLM calls will fail.")

    async def get_response(
        self, 
        prompt: str, 
        system_prompt: Optional[str] = None,
        history: Optional[List[Dict[str, str]]] = None
    ) -> str:
        messages = []
        
        if system_prompt:
            messages.append(SystemMessage(content=system_prompt))
            
        if history:
            for msg in history:
                if msg["role"] == "user":
                    messages.append(HumanMessage(content=msg["content"]))
                elif msg["role"] == "assistant":
                    messages.append(AIMessage(content=msg["content"]))
                    
        messages.append(HumanMessage(content=prompt))
        
        if not settings.is_ai_enabled:
            return "AI functions are currently disabled because the OPENAI_API_KEY is not configured in the backend .env file. Please add your API key to enable chat functionality."

        try:
            response = await self.llm.ainvoke(messages)
            return response.content
        except Exception as e:
            app_logger.error(f"Error calling LLM: {str(e)}")
            raise e

    def bind_tools(self, tools: List[Any]):
        """Binds tools for function calling capabilities"""
        self.llm = self.llm.bind_tools(tools)
        return self

llm_client = LLMClient()
