import os
from dotenv import load_dotenv

load_dotenv()

# Ollama Configuration (Local LLM)
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")

# Server Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",")

# Execution Configuration
MAX_EXECUTION_TIME = int(os.getenv("MAX_EXECUTION_TIME", 10))
SANDBOX_ENABLED = os.getenv("SANDBOX_ENABLED", "true").lower() == "true"
