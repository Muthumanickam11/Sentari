from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse
from app.agents.agent_controller import agent_controller
from app.utils.logger import app_logger

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        app_logger.info(f"Received chat request: {request.message}")
        
        # Process through agent controller
        result = await agent_controller.process_user_input(
            user_id=request.user_id or "anonymous",
            message=request.message
        )
        
        return ChatResponse(
            response=result["response"],
            steps=result["steps"],
            metadata=result.get("metadata", {})
        )
        
    except Exception as e:
        app_logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
