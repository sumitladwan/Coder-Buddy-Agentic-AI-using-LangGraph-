# 🚀 Quick Start - Coder Buddy

## Starting the Services (Port 11500)

Your project is configured to use **Ollama on port 11500**. Use these scripts to start everything:

### Option 1: Windows Batch (Easiest)
```bash
run_ollama.bat
```
- Opens a terminal that runs Ollama on port 11500
- Keep this terminal open while working

### Option 2: PowerShell
```powershell
.\run_ollama.ps1
```
- Same as batch file, but uses PowerShell
- Keep this terminal open while working

### Manual Command (Any OS)
```bash
set OLLAMA_HOST=127.0.0.1:11500
ollama serve
```

---

## Complete Startup Sequence

### Terminal 1: Ollama (Keep Running)
```bash
run_ollama.bat
# or
.\run_ollama.ps1
```
Output should show: `Listening on 127.0.0.1:11500`

### Terminal 2: Backend (Keep Running)
```bash
cd backend
python main.py
```
Output should show: `🚀 Coder Buddy Backend Starting...`

### Terminal 3: Frontend
```bash
cd frontend
npm run dev
```
Output should show: `➜  Local: http://localhost:5174/`

---

## Access Your Application

- 🌐 **Frontend UI**: http://localhost:5174
- 📚 **API Docs**: http://localhost:8000/docs
- 🤖 **Ollama Server**: http://localhost:11500/api/health

---

## Configuration

✅ **Already Configured for Port 11500:**
- Backend `.env`: `OLLAMA_BASE_URL=http://localhost:11500`
- Ollama port: Set via `OLLAMA_HOST` environment variable

No additional setup needed! Just use the scripts above.

---

## Troubleshooting

**Q: Ollama says "Address already in use"?**
- Kill the process using port 11500
- Or use a different port: `set OLLAMA_HOST=127.0.0.1:11501`

**Q: Backend can't connect to Ollama?**
- Make sure Ollama is running first (Terminal 1)
- Verify port is 11500: Check Ollama startup logs

**Q: Port 5174 instead of 5173?**
- This is normal! Vite auto-increments if 5173 is busy
- Use whatever port is shown in the output

---

## Useful Commands

```bash
# Test Ollama is working
curl http://localhost:11500/api/health

# Test Backend is working
curl http://localhost:8000/health

# Pull a different model (if needed)
ollama pull llama2
ollama pull codellama
ollama pull neural-chat
```

---

Happy coding! 🎉
