# app/routers/agent_router.py
from fastapi import APIRouter, HTTPException, status
from ..models.chat_model import ChatRequest, ChatResponse
from ..core.agent_list import get_available_agents, is_valid_agent
from datetime import datetime

router = APIRouter(tags=["agents"])

# Agent mapping
AGENT_MAPPING = {
    "basicagent": BasicAgent,
    "toolagent": ToolAgent,
    "researchagent": ResearchAgent
}

@router.get("/agents")
async def list_agents():
    """List available agents"""
    agents = get_available_agents()
    return {
        "total": len(agents),
        "agents": agents
    }

@router.post("/chat", response_model=ChatResponse)
async def universal_chat(request: ChatRequest):
    """Universal chat endpoint - routes to correct agent based on payload"""
    try:
        # Validate agent name
        if not is_valid_agent(request.agent_name):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid agent name: {request.agent_name}"
            )
        
        # Get agent class from mapping
        agent_class = AGENT_MAPPING.get(request.agent_name)
        if not agent_class:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Agent not found: {request.agent_name}"
            )
        
        # Create agent instance
        agent = agent_class(request.chat_id)
        
        # Process message
        response = await agent.process_message(request.message, request.user_id)
        
        # Return standardized response
        return ChatResponse(
            type="message",
            content=response.get("content", ""),
            chat_id=request.chat_id,
            agent_name=request.agent_name,
            timestamp=datetime.now()
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process message: {str(e)}"
        )
