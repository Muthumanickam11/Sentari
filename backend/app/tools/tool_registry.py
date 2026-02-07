from typing import List, Dict, Any, Callable
from app.utils.logger import app_logger
import datetime

class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
        self._register_default_tools()

    def register_tool(self, name: str, func: Callable):
        self.tools[name] = func
        app_logger.info(f"Registered tool: {name}")

    def _register_default_tools(self):
        # Example Tool 1: Get Current Time
        def get_current_time(**kwargs):
            return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Example Tool 2: Simple Calculator
        def calculator(expression: str, **kwargs):
            try:
                # Basic safety: only evaluation of numbers and basic operators
                return eval(expression, {"__builtins__": None}, {})
            except Exception as e:
                return f"Error: {e}"

        self.register_tool("get_current_time", get_current_time)
        self.register_tool("calculator", calculator)

    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        if tool_name not in self.tools:
            app_logger.error(f"Tool {tool_name} not found")
            return f"Error: Tool {tool_name} not found"
        
        try:
            app_logger.info(f"Executing tool {tool_name} with args {kwargs}")
            return self.tools[tool_name](**kwargs)
        except Exception as e:
            app_logger.error(f"Error executing tool {tool_name}: {e}")
            return f"Error: {e}"

    def get_tool_definitions(self) -> List[Dict[str, Any]]:
        """Returns JSON schema definitions of tools for LLM use."""
        # Simplified for now
        tool_defs = [
            {
                "type": "function",
                "function": {
                    "name": "get_current_time",
                    "description": "Returns the current date and time",
                    "parameters": {"type": "object", "properties": {}}
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "calculator",
                    "description": "Evaluates a simple mathematical expression",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "expression": {"type": "string", "description": "Math expression like '2 + 2'"}
                        },
                        "required": ["expression"]
                    }
                }
            }
        ]
        return tool_defs

tool_registry = ToolRegistry()
