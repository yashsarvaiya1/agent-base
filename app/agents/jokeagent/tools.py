# app/agents/jokeagent/tools.py
from langchain_core.tools import tool
import httpx

@tool
async def get_random_joke() -> str:
    """Fetch a random joke from the official joke API"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get("https://official-joke-api.appspot.com/random_joke")
            joke_data = response.json()
            
            # Return simple string
            return f"{joke_data['setup']} - {joke_data['punchline']}"
    
    except Exception as e:
        return f"Failed to fetch joke: {str(e)}"
