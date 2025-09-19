from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    """Model for creating/updating a user"""
    user_id: str = Field(..., min_length=1, max_length=255, description="Unique user identifier")
    name: str = Field(..., min_length=1, max_length=255, description="User's display name")
    email: Optional[EmailStr] = Field(None, description="User's email address")
    message_limit: int = Field(20, ge=0, description="Message limit per hour window")

class UserResponse(BaseModel):
    """Model for user response"""
    user_id: str
    name: str
    email: Optional[str]
    message_limit: int
    created_at: datetime

class ErrorResponse(BaseModel):
    """Standard error response"""
    error: str
    message: str
