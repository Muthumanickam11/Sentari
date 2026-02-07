from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.utils.logger import app_logger

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        description="Full AI Agent Backend with RAG and Memory",
        version="1.0.0"
    )

    # Middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Adjust for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Root endpoint
    @app.get("/")
    async def root():
        return {"message": "Welcome to Nalam AI API", "status": "running"}

    # Include routers
    from app.api.chat import router as chat_router
    app.include_router(chat_router, prefix="/api/v1", tags=["chat"])

    @app.on_event("startup")
    async def startup_event():
        app_logger.info("Initializing Nalam AI Backend...")
        
        # Check API Keys and report status
        key_status = settings.check_keys()
        if key_status["missing_required"]:
            app_logger.warning(f"CRITICAL: Missing required API keys: {', '.join(key_status['missing_required'])}")
            app_logger.warning("Please update your .env file to enable full AI functionality.")
        else:
            app_logger.info("All required API keys are configured.")
            
        app_logger.info(f"Optional Pinecone Status: {key_status['pinecone_optional']}")

    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
