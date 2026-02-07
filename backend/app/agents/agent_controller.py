from typing import List, Dict, Any, Optional
from app.llm.llm_client import llm_client
from app.rag.retriever import retriever
from app.memory.short_term import short_term_memory
from app.memory.vector_memory import vector_memory
from app.agents.planner import planner
from app.agents.executor import executor
from app.tools.tool_registry import tool_registry
from app.utils.logger import app_logger

class AgentController:
    def __init__(self):
        self.system_prompt = """
        You are a highly capable AI assistant called Nalam.
        You have access to RAG knowledge, short-term memory, and tool-calling capabilities.
        Use these resources to provide accurate, safe, and helpful responses.
        """

    async def process_user_input(self, user_id: str, message: str) -> Dict[str, Any]:
        app_logger.info(f"Processing input for user {user_id}: {message}")

        # 1. Fetch relevant past memories (Vector Memory)
        past_memories = vector_memory.search_memory(message)
        memory_context = "\n".join(past_memories) if past_memories else "No relevant past memories."

        # 2. Retrieve knowledge (RAG)
        rag_context = await retriever.get_relevant_context(message)

        # 3. Plan steps (Planner)
        plan = await planner.generate_plan(message)

        # 4. Bind tools and get response
        llm_client_with_tools = llm_client.bind_tools(tool_registry.get_tool_definitions())
        
        # Construct full prompt with context
        context_prompt = f"""
        User Message: {message}
        
        ### Context:
        Long-term Memory: {memory_context}
        Knowledge Base (RAG): {rag_context}
        Planned Steps: {plan}
        """

        # Generate response
        response_text = await llm_client.get_response(
            context_prompt, 
            system_prompt=self.system_prompt,
            history=short_term_memory.get_messages()
        )

        # 5. Store current step in short-term memory
        short_term_memory.add_message("user", message)
        short_term_memory.add_message("assistant", response_text)

        # 6. Store important snippets in vector memory
        vector_memory.add_memory(f"User asked: {message}. Assistant responded: {response_text[:100]}...")

        return {
            "response": response_text,
            "steps": plan,
            "metadata": {
                "memory_used": len(past_memories),
                "rag_used": True
            }
        }

agent_controller = AgentController()
