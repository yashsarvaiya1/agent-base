from fastapi import FastAPI

app = FastAPI(
    title="AI Backend API",
    description="AI-powered backend with multi-agent support",
    version="1.0.0",
)


@app.get("/health")
async def health_check():
    """Health check endpoint to verify the service is running"""
    return {"status": "healthy", "message": "AI Backend API is running successfully"}
