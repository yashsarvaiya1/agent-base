import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()

class DatabaseConnection:
    def __init__(self):
        self.pool = None
    
    async def connect(self):
        """Connect to database and create it if needed"""
        if self.pool is not None:
            return
        
        # Get database info from .env file
        host = os.getenv("POSTGRES_HOST", "localhost")
        user = os.getenv("POSTGRES_USER", "postgres") 
        password = os.getenv("POSTGRES_PASSWORD")
        database = os.getenv("POSTGRES_DB", "ai_backend")
        port = int(os.getenv("POSTGRES_PORT", "5432"))
        
        try:
            # Step 1: Connect to PostgreSQL (without our database)
            temp_conn = await asyncpg.connect(
                host=host, user=user, password=password, database="postgres", port=port
            )
            
            # Step 2: Check if our database exists, create if not
            exists = await temp_conn.fetchval(
                "SELECT 1 FROM pg_database WHERE datname = $1", database
            )
            
            if not exists:
                await temp_conn.execute(f'CREATE DATABASE "{database}"')
            
            await temp_conn.close()
            
            # Step 3: Connect to our actual database
            connection_string = f"postgresql://{user}:{password}@{host}:{port}/{database}"
            self.pool = await asyncpg.create_pool(connection_string, min_size=2, max_size=10)
            
        except Exception as e:
            raise Exception(f"Database connection failed: {e}")
    
    async def get_pool(self):
        """Get database pool, connect if needed"""
        if self.pool is None:
            await self.connect()
        return self.pool
    
    async def health_check(self):
        """Check database health"""
        try:
            pool = await self.get_pool()
            async with pool.acquire() as conn:
                await conn.fetchval("SELECT 1")
            return "connected"
        except Exception:
            return "error"

# Global database connection instance
db = DatabaseConnection()

# Legacy functions for backward compatibility
async def connect_database():
    await db.connect()

async def check_database_health():
    return await db.health_check()
