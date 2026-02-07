from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class Message(BaseModel):
    role: str = Field(..., description="Role of the message sender (user, assistant, system)")
    content: str = Field(..., description="Content of the message")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class ChatRequest(BaseModel):
    message: str = Field(..., description="User input message")
    history: Optional[List[Message]] = Field(default_factory=list, description="Conversation history")
    user_id: Optional[str] = Field(None, description="Unique user identifier for long-term memory")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Additional context metadata")

class ToolCall(BaseModel):
    name: str
    args: Dict[str, Any]
    result: Optional[Any] = None

class ChatResponse(BaseModel):
    response: str = Field(..., description="AI generated response")
    steps: Optional[List[str]] = Field(None, description="Steps taken by the agent")
    tool_calls: Optional[List[ToolCall]] = Field(None, description="Tools used during processing")
    sources: Optional[List[Dict[str, Any]]] = Field(None, description="RAG sources used")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)
