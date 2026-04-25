from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from config import CORS_ORIGINS, API_HOST, API_PORT
from routes.solve import router as solve_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Coder Buddy Backend Starting...")
    yield
    # Shutdown
    print("👋 Coder Buddy Backend Shutting Down...")


# Create FastAPI application
app = FastAPI(
    title="Coder Buddy API",
    description="AI-Powered Coding Assistant using LangGraph",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(solve_router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Coder Buddy API",
        "version": "1.0.0",
        "endpoints": {
            "docs": "/docs",
            "health": "/api/v1/health",
            "solve": "/api/v1/solve"
        }
    }


@app.get("/health")
async def health():
    """Health check"""
    return {
        "status": "healthy"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=API_HOST,
        port=API_PORT,
        reload=True
    )
