from fastapi import FastAPI
from app.routers.user_router import router as UserRouter

app = FastAPI(
    title="AI Backend API",
    description="AI-powered backend with multi-agent support", 
    version="1.0.0"
)

app.include_router(UserRouter)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    # Import here to avoid issues
    from app.core.db import db_pool, connect_database, check_database_health
    from app.core.redis import redis_client, connect_redis, check_redis_health
    
    # Connect if not already connected
    if db_pool is None:
        await connect_database()
    
    if redis_client is None:
        await connect_redis()
    
    # Check health
    db_status = await check_database_health()
    redis_status = await check_redis_health()
    
    return {
        "status": "healthy",
        "services": {
            "database": db_status,
            "redis_cache": redis_status
        },
        "message": "AI Backend API is running!"
    }
