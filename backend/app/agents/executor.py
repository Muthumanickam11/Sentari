from typing import List, Any
from app.tools.tool_registry import tool_registry
from app.utils.logger import app_logger

class Executor:
    def __init__(self):
        pass

    async def execute_steps(self, steps: List[str]) -> List[Any]:
        results = []
        for step in steps:
            app_logger.info(f"Executing step: {step}")
            # Real executor would parse tools from steps or call LLM again
            # For now, it's a pass-through
            results.append(f"Executed: {step}")
        return results

executor = Executor()
