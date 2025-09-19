import redis.asyncio as redis
import os
from dotenv import load_dotenv

load_dotenv()

# Simple Redis connection
redis_client = None

async def connect_redis():
    """Connect to Redis"""
    global redis_client
    
    host = os.getenv("REDIS_HOST", "localhost")
    port = int(os.getenv("REDIS_PORT", "6379"))
    password = os.getenv("REDIS_PASSWORD")
    
    redis_client = redis.Redis(host=host, port=port, password=password)
    
    # Test if Redis is working
    await redis_client.ping()
    print("✅ Redis connected!")

async def check_redis_health():
    """Simple health check - just ping Redis"""
    try:
        await redis_client.ping()
        return "connected"
    except:
        return "error"
