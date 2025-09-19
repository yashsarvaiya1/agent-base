# app/core/agent_list.py
# Simple list of available agents
AVAILABLE_AGENTS = [
    "basicagent",
    "toolagent", 
    "researchagent"
    # Add new agents here manually
]

def get_available_agents():
    return AVAILABLE_AGENTS

def is_valid_agent(agent_name: str) -> bool:
    return agent_name in AVAILABLE_AGENTS
