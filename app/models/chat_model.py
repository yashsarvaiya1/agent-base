# app/models/chat_models.py
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime

class ChatCreate(BaseModel):
    """Create new chat"""
    user_id: str = Field(..., description="User ID")
    chat_name: Optional[str] = Field(None, description="Optional chat name")
    agent_name: str = Field(..., description="Agent to use for this chat")

class ChatRequest(BaseModel):
    """Send message to chat"""
    user_id: str = Field(..., description="User ID")
    chat_id: str = Field(..., description="Chat ID") 
    agent_name: str = Field(..., description="Agent name")
    message: str = Field(..., description="User message")

class ChatResponse(BaseModel):
    """Agent response"""
    type: Literal["message", "confirmation", "error", "limit_exceeded"]
    content: str
    chat_id: str
    agent_name: str
    timestamp: datetime

class ChatInfo(BaseModel):
    """Chat information"""
    chat_id: str
    user_id: str
    chat_name: Optional[str]
    agent_name: str
    created_at: datetime
