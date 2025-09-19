# AI Backend API

> AI-powered backend with multi-agent support using FastAPI, LangGraph, PostgreSQL, and Redis

## 🚀 Technology Stack

- **FastAPI** - Modern, fast Python web framework for building APIs
- **LangGraph** - Agent workflow framework with PostgreSQL checkpoints
- **PostgreSQL** - Database for persistent conversation memory
- **Redis** - In-memory data store for rate limiting
- **Google AI (Gemini)** - Large language model integration
- **Tavily** - Search API for web information retrieval
- **Docker** - Containerized database services

## 📋 Prerequisites

- Python 3.8+
- Docker Desktop
- Google API Key (for Gemini)
- Tavily API Key (for search functionality)

## 🔧 Setup Instructions

### 1. Clone Repository
```bash
git clone <your-repo-url>
cd ai-backend
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start Database Services
Start PostgreSQL container:
```bash
docker run --name ai-backend-postgres -d -p 5432:5432 -e POSTGRES_PASSWORD=your_secure_password -e POSTGRES_USER=postgres -v postgres_data:/var/lib/postgresql/data postgres:15-alpine
```

Start Redis container:
```bash
docker run --name ai-backend-redis -d -p 6379:6379 -v redis_data:/data redis:7-alpine redis-server --requirepass your_redis_password
```

Verify containers are running:
```bash
docker ps
```

### 4. Environment Configuration
Create a `.env` file in the project root:
```env
# Google AI Configuration
GOOGLE_API_KEY=your_google_api_key

# Tavily Search Configuration
TAVILY_API_KEY=your_tavily_api_key

# PostgreSQL Configuration
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_secure_password
POSTGRES_DB=ai_backend

# LangGraph PostgreSQL Connection String
POSTGRES_URI=postgresql://postgres:your_secure_password@localhost:5432/ai_backend

# Redis Configuration
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_PASSWORD=your_redis_password
REDIS_URL=redis://:your_redis_password@localhost:6379/0

# App Configuration
PORT=9090
```

### 5. Run the Application
```bash
fastapi dev main.py --port 9090
```

## 🌐 API Endpoints

### Health Check
- **GET** `/health` - Service health status

Access the application at:
- API: `http://localhost:9090`
- Health Check: `http://localhost:9090/health`
- Interactive Docs: `http://localhost:9090/docs`
- ReDoc: `http://localhost:9090/redoc`

## 📁 Project Structure

```
ai-backend/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables (create this)
├── .gitignore            # Git ignore file
├── README.md             # Project documentation
└── app/                  # Application code (future)
    ├── core/             # Core functionality
    └── agents/           # Agent implementations
        └── basic_chatbot/
            ├── agent.py
            ├── graph.py
            ├── nodes.py
            ├── schema.py
            ├── state.py
            └── tools.py
```

## 🛠 Container Management

### Stop containers:
```bash
docker stop ai-backend-postgres ai-backend-redis
```

### Start existing containers:
```bash
docker start ai-backend-postgres ai-backend-redis
```

### Remove containers (if needed):
```bash
docker rm ai-backend-postgres ai-backend-redis
```

### View logs:
```bash
docker logs ai-backend-postgres
docker logs ai-backend-redis
```

## 🔍 Features (Planned)

- ✅ Health check endpoint
- 🔄 User management system
- 🔄 Multi-agent chat system  
- 🔄 Conversation persistence with LangGraph
- 🔄 Redis-based rate limiting
- 🔄 Google AI integration
- 🔄 Web search capabilities
- 🔄 Confirmation workflows
