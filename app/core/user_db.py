from typing import Optional
from ..models.user_model import UserCreate, UserResponse
from .db import db

async def upsert_user(user_data: UserCreate) -> UserResponse:
    """Create new user or update existing user"""
    pool = await db.get_pool()
    
    # Create table first
    async with pool.acquire() as conn:
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id VARCHAR(255) PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                email VARCHAR(255),
                message_limit INTEGER DEFAULT 20,
                created_at TIMESTAMP DEFAULT NOW()
            )
        """)
    
    # Insert/update user
    async with pool.acquire() as conn:
        result = await conn.fetchrow("""
            INSERT INTO users (user_id, name, email, message_limit)
            VALUES ($1, $2, $3, $4)
            ON CONFLICT (user_id) 
            DO UPDATE SET 
                name = EXCLUDED.name,
                email = EXCLUDED.email,
                message_limit = EXCLUDED.message_limit
            RETURNING user_id, name, email, message_limit, created_at
        """, user_data.user_id, user_data.name, user_data.email, user_data.message_limit)
        
        return UserResponse(
            user_id=result['user_id'],
            name=result['name'],
            email=result['email'],
            message_limit=result['message_limit'],
            created_at=result['created_at']
        )

async def get_user(user_id: str) -> Optional[UserResponse]:
    """Get user by user_id"""
    pool = await db.get_pool()
        
    async with pool.acquire() as conn:
        result = await conn.fetchrow("""
            SELECT user_id, name, email, message_limit, created_at
            FROM users 
            WHERE user_id = $1
        """, user_id)
        
        if result:
            return UserResponse(
                user_id=result['user_id'],
                name=result['name'],
                email=result['email'],
                message_limit=result['message_limit'],
                created_at=result['created_at']
            )
        return None
