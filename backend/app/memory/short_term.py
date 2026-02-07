from langchain_classic.memory import ConversationBufferMemory
from typing import List, Dict, Any
from app.utils.logger import app_logger

class ShortTermMemory:
    def __init__(self):
        self.memory = ConversationBufferMemory(return_messages=True)
        app_logger.info("Initialized ShortTermMemory")

    def add_message(self, role: str, content: str):
        if role == "user":
            self.memory.chat_memory.add_user_message(content)
        elif role == "assistant":
            self.memory.chat_memory.add_ai_message(content)

    def get_messages(self) -> List[Dict[str, str]]:
        messages = []
        for msg in self.memory.chat_memory.messages:
            role = "user" if msg.type == "human" else "assistant"
            messages.append({"role": role, "content": msg.content})
        return messages

    def clear(self):
        self.memory.clear()
        app_logger.info("Short-term memory cleared")

short_term_memory = ShortTermMemory()
