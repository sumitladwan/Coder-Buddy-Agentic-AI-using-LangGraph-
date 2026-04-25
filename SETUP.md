# Coder Buddy - Complete Setup Guide

This guide will walk you through setting up the Coder Buddy application on your local machine with **Ollama** (local LLM, no API costs!).

## Prerequisites

Make sure you have the following installed:

1. **Python 3.8 or higher**
   - Download from https://www.python.org/downloads/
   - Verify: `python --version`

2. **Node.js 16 or higher**
   - Download from https://nodejs.org/
   - Verify: `node --version` and `npm --version`

3. **Ollama** (Local LLM - Free!)
   - Download from https://ollama.ai/
   - Install the application
   - Verify: `ollama --version`

## Step 1: Setup Ollama (Important!)

### Install Ollama

1. Visit https://ollama.ai/
2. Download and install Ollama for your platform
3. Follow the platform-specific instructions

### Download a Language Model

```bash
# Pull a model (one-time download, ~4-5GB)
ollama pull mistral
# Or try: ollama pull llama2, neural-chat, codellama, etc.
```

### Start Ollama Server (Port 11500)

**🎯 Easy Method** - Use the provided startup script:

```bash
# Windows Command Prompt
run_ollama.bat

# OR PowerShell
.\run_ollama.ps1
```

**Manual Method** - Set environment variable and run:

```bash
# Windows Command Prompt
set OLLAMA_HOST=127.0.0.1:11500
ollama serve

# Windows PowerShell
$env:OLLAMA_HOST = "127.0.0.1:11500"
ollama serve

# macOS/Linux
export OLLAMA_HOST=127.0.0.1:11500
ollama serve
```

✅ **Already Configured!** The backend is pre-configured for port 11500 in `.env`:
```bash
OLLAMA_BASE_URL=http://localhost:11500
```

Keep this terminal open. Ollama should be running before starting the backend!

## Backend Setup

### Step 1: Navigate to Backend Directory
```bash
cd backend
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Backend is Pre-Configured!
No `.env` setup needed! The backend is automatically configured for Ollama:
- Base URL: `http://localhost:11434`
- Model: `mistral` (configurable in `.env` if needed)

If you want to customize, edit `.env`:
```bash
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=mistral  # or llama2, neural-chat, codellama, etc.
```

### Step 5: Run the Backend Server
```bash
python main.py
```

You should see output like:
```
🚀 Coder Buddy Backend Starting...
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

### Step 7: Verify Backend is Working
Open your browser and go to: `http://localhost:8000/docs`

You should see the Swagger API documentation.

**⚠️ Important**: Make sure Ollama is still running in another terminal!

## Frontend Setup

### Step 1: Open a New Terminal/Command Prompt

### Step 2: Navigate to Frontend Directory
```bash
cd frontend
```

### Step 3: Install Dependencies
```bash
npm install
```

### Step 4: Create Environment File (Optional)
```bash
# Copy the example file
cp .env.example .env.local
```

Edit `.env.local` if needed:
```
VITE_API_URL=http://localhost:8000/api/v1
```

### Step 5: Run Development Server
```bash
npm run dev
```

You should see output like:
```
  VITE v5.0.8  ready in 234 ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

### Step 6: Open in Browser
Navigate to: `http://localhost:5173/`

## Verifying Everything Works

### Test 1: Check Backend Health
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy"}
```

### Test 2: Try a Simple Problem
1. Go to `http://localhost:5173/`
2. Enter: "Write a function to add two numbers"
3. Select Python as language
4. Click "Solve Problem"
5. Wait for the AI to solve it

## Troubleshooting

### Backend Issues

#### Error: "Connection refused" or "Failed to connect to Ollama"
- Make sure Ollama is running: `ollama serve`
- **Check the Ollama port**: Look for "Listening on 127.0.0.1:XXXXX" in Ollama logs
  - If port is **11500**, update `backend/.env`: `OLLAMA_BASE_URL=http://localhost:11500`
  - If port is **11434**, update `backend/.env`: `OLLAMA_BASE_URL=http://localhost:11434`
- Install a model if needed: `ollama pull mistral`
- Restart backend after updating the port

#### Error: "No module named 'langchain'"
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Error: "Model not found in Ollama"
```bash
# Download the model
ollama pull mistral
# Then restart backend
```

#### Error: "Address already in use"
- The port 8000 is already in use
- Change `API_PORT` in `.env` to another port (e.g., 8001)
- Or kill the process using port 8000

#### Backend runs slowly on first request
- This is normal when using large models with Ollama
- First request loads the model into memory
- Subsequent requests are faster
- Consider using a smaller model like `mistral`

### Frontend Issues

#### Error: "Failed to fetch from /api/v1/..."
- Ensure backend is running on port 8000
- Check CORS_ORIGINS in backend `.env`
- Check browser console (F12) for detailed errors

#### Error: "Module not found"
```bash
npm install
npm run dev
```

#### Port 5173 already in use
The dev server will automatically use the next available port (5174, 5175, etc.)

### General Issues

#### Code execution timeout
- Default timeout is 10 seconds
- Increase `MAX_EXECUTION_TIME` in backend `.env` if needed

#### CORS errors
- Make sure backend has correct `CORS_ORIGINS` in `.env`
- Frontend URL should be listed there

#### API returns empty responses
- Check if OpenAI API key is valid
- Ensure you have API credits
- Check OpenAI's system status

## Development Workflow

### Making Changes to Backend
1. Edit files in `backend/`
2. Server auto-reloads (due to `reload=True` in main.py)
3. Refresh your browser or API client

### Making Changes to Frontend
1. Edit files in `frontend/src/`
2. Vite hot-reloads automatically
3. Changes appear instantly in browser

### Building for Production

#### Backend
```bash
cd backend
# Backend is already production-ready
# Deploy with:
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
```

#### Frontend
```bash
cd frontend
npm run build
# Creates optimized build in 'dist' folder
# Deploy this folder to your hosting service
```

## Project Structure Overview

```
coder_buddy/
├── backend/
│   ├── main.py                 # FastAPI app entry point
│   ├── config.py               # Configuration
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Your environment config
│   ├── agents/
│   │   └── code_agent.py       # Main LangGraph agent
│   ├── tools/
│   │   ├── code_executor.py    # Code execution sandbox
│   │   └── code_analyzer.py    # Code analysis tools
│   ├── routes/
│   │   └── solve.py            # API routes
│   └── models/
│       └── schemas.py          # Data models
│
└── frontend/
    ├── src/
    │   ├── App.tsx             # Main React component
    │   ├── services/
    │   │   └── api.ts          # API client
    │   └── components/         # UI components
    ├── package.json            # Node dependencies
    ├── vite.config.ts          # Vite configuration
    └── index.html              # HTML template
```

## Next Steps

1. **Try the examples**: Use the quick example buttons in the UI
2. **Explore the API**: Visit `http://localhost:8000/docs`
3. **Customize**: Modify the prompt in `backend/agents/code_agent.py`
4. **Extend**: Add support for more languages or custom tools

## Getting Help

- **Backend errors**: Check `backend/` files and error logs
- **Frontend errors**: Check browser DevTools (F12)
- **API errors**: Check `http://localhost:8000/docs` for API details
- **OpenAI errors**: Verify API key and check account credits

## Important Notes

⚠️ **For Development Only**
- The `.env` file contains sensitive information
- Never commit `.env` to version control
- Use `.env.example` as a template

🔒 **Security Considerations**
- Code execution is sandboxed but limited
- Don't expose API publicly without authentication
- Add rate limiting for production
- Use HTTPS in production

💡 **Performance Tips**
- Use `gpt-3.5-turbo` for faster responses if cost is a concern
- Increase timeout for complex problems
- Cache solutions if possible

## Support

For issues or questions:
1. Check this guide first
2. Review the main README.md
3. Check the code comments
4. Open an issue with error details
