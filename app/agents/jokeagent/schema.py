# app/agents/jokeagent/schema.py
from pydantic import BaseModel, Field
from typing import List

class JokeAPIResponse(BaseModel):
    """Final API response schema - what gets returned to user"""
    message: str = Field(description="The final joke message to user")
    role: str = Field(description="Role of responder, usually 'assistant'")
    retry_count: int = Field(description="Number of attempts made")
    critic_reasons: List[str] = Field(description="List of critic feedback for each attempt")
    joke: str = Field(description="The final selected joke")

class CriticDecision(BaseModel):
    decision: str = Field(description="Either 'pass' or 'fail'")
    reason: str = Field(description="Brief reason for the decision")
