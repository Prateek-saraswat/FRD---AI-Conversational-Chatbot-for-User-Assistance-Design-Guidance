"""API router configuration."""
from fastapi import APIRouter

from app.api.v1 import chat, voice, design, feedback

api_router = APIRouter()

# Include API version routers
api_router.include_router(chat.router, prefix="/chat", tags=["Chat"])
api_router.include_router(voice.router, prefix="/voice", tags=["Voice"])
api_router.include_router(design.router, prefix="/design", tags=["Design"])
api_router.include_router(feedback.router, prefix="/feedback", tags=["Feedback"])
