# Quick Start Guide - 5 Minutes

## Prerequisites
- Python 3.8+
- Node.js 16+
- **Ollama** installed and running (no API key needed!)

## Step 0: Install and Run Ollama

```bash
# Download Ollama from https://ollama.ai/
# Install and start Ollama service

# Pull a model (one-time download)
ollama pull mistral
# Or try: ollama pull llama2, neural-chat, etc.

# Start Ollama server (usually runs automatically)
ollama serve
```

Ollama will run at: `http://localhost:11434`

## Step 1: Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# No .env setup needed! It's already configured for Ollama

# Run backend
python main.py
```

The backend will start at: `http://localhost:8000`

## Step 2: Frontend Setup (2 minutes)

Open a **NEW terminal** and run:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

The frontend will start at: `http://localhost:5173`

## Step 3: Test It! (1 minute)

1. Open `http://localhost:5173` in your browser
2. Enter a problem: "Write a function to reverse a string"
3. Click "Solve Problem"
4. Watch the AI solve it step-by-step!

## Common Issues

| Issue | Solution |
|-------|----------|
| Backend can't find Ollama | Make sure `ollama serve` is running |
| Model not found error | Run `ollama pull mistral` to download |
| Frontend can't connect | Make sure backend is running on port 8000 |
| "Address already in use" | Change `API_PORT` in backend `.env` to another port |
| First request is slow | Normal - model is loading. Subsequent requests are faster |

## Ollama Models Available

Choose any of these models (larger = slower but better quality):

- `mistral` (7B) - Fastest, good quality ⭐ Recommended
- `neural-chat` (7B) - Good for conversations
- `llama2` (7B) - General purpose
- `llama2:13b` - Better quality, slower
- `codellama` (7B) - Specialized for code!
- `dolphin-mixtral` (8x7B) - Very good, requires more RAM

## API Documentation

Visit `http://localhost:8000/docs` to see all available API endpoints.

## Example Problems to Try

- "Write a function to check if a string is a palindrome"
- "Find the longest palindromic substring in a string"
- "Implement binary search"
- "Merge two sorted arrays"
- "Find duplicate elements in an array"

## Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Check [SETUP.md](SETUP.md) for comprehensive setup instructions
3. Explore the API at `http://localhost:8000/docs`
4. Customize the agent prompts if needed

---

**That's it! You're ready to use Coder Buddy! 🎉**

All LLM processing happens locally with Ollama - **no API costs, completely free!**
