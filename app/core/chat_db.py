# app/core/chat_db.py
import uuid
from typing import List, Optional
from datetime import datetime
from ..models.chat_model import ChatCreate, ChatInfo
from .db import db

async def create_chat_table():
    """Create chats table if it doesn't exist"""
    pool = await db.get_pool()
    async with pool.acquire() as conn:
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS chats (
                chat_id VARCHAR(255) PRIMARY KEY,
                user_id VARCHAR(255) NOT NULL,
                chat_name VARCHAR(255),
                agent_name VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT NOW()
            )
        """)

async def create_chat(chat_data: ChatCreate) -> ChatInfo:
    """Create new chat"""
    await create_chat_table()
    
    # Generate UUID for chat_id
    chat_id = str(uuid.uuid4())
    
    pool = await db.get_pool()
    async with pool.acquire() as conn:
        result = await conn.fetchrow("""
            INSERT INTO chats (chat_id, user_id, chat_name, agent_name)
            VALUES ($1, $2, $3, $4)
            RETURNING chat_id, user_id, chat_name, agent_name, created_at
        """, chat_id, chat_data.user_id, chat_data.chat_name, chat_data.agent_name)
        
        return ChatInfo(
            chat_id=result['chat_id'],
            user_id=result['user_id'],
            chat_name=result['chat_name'],
            agent_name=result['agent_name'],
            created_at=result['created_at']
        )

async def get_user_chats(user_id: str) -> List[ChatInfo]:
    """Get all chats for a user"""
    pool = await db.get_pool()
    async with pool.acquire() as conn:
        results = await conn.fetch("""
            SELECT chat_id, user_id, chat_name, agent_name, created_at
            FROM chats 
            WHERE user_id = $1
            ORDER BY created_at DESC
        """, user_id)
        
        return [
            ChatInfo(
                chat_id=r['chat_id'],
                user_id=r['user_id'], 
                chat_name=r['chat_name'],
                agent_name=r['agent_name'],
                created_at=r['created_at']
            )
            for r in results
        ]

async def get_chat(chat_id: str) -> Optional[ChatInfo]:
    """Get specific chat"""
    pool = await db.get_pool()
    async with pool.acquire() as conn:
        result = await conn.fetchrow("""
            SELECT chat_id, user_id, chat_name, agent_name, created_at
            FROM chats
            WHERE chat_id = $1
        """, chat_id)
        
        if result:
            return ChatInfo(
                chat_id=result['chat_id'],
                user_id=result['user_id'],
                chat_name=result['chat_name'], 
                agent_name=result['agent_name'],
                created_at=result['created_at']
            )
        return None

async def delete_chat(chat_id: str) -> bool:
    """Delete chat"""
    pool = await db.get_pool()
    async with pool.acquire() as conn:
        result = await conn.execute("""
            DELETE FROM chats WHERE chat_id = $1
        """, chat_id)
        return result == "DELETE 1"
