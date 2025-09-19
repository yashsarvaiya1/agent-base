# app/agents/jokeagent/state.py
from typing import Annotated, Optional, List
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

class JokeAgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    joke_content: Optional[str]  # Just the joke string
    critic_decision: Optional[str]  # "pass" or "fail"
    retry_count: int  # Track retry attempts
    critic_reasons: List[str]  # List of critic reasons for each attempt
    final_response: Optional[dict]  # Final API response
