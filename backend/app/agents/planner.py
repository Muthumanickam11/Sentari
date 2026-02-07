from typing import List
from app.llm.llm_client import llm_client
from app.utils.logger import app_logger

class Planner:
    def __init__(self):
        self.system_prompt = """
        You are an AI planner. Your goal is to break down complex user requests into simple, logical steps.
        For each request, output a numbered list of steps needed to fulfill it.
        Be concise and focus only on the logical sequence of operations.
        """

    async def generate_plan(self, user_query: str) -> List[str]:
        app_logger.info(f"Generating plan for: {user_query}")
        prompt = f"Break down this request into logical steps: {user_query}"
        
        response = await llm_client.get_response(prompt, system_prompt=self.system_prompt)
        # Simple extraction of steps from the numbered list
        steps = [line.strip() for line in response.split('\n') if line.strip()]
        return steps

planner = Planner()
