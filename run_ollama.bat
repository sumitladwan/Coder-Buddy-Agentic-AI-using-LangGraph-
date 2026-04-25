@echo off
REM Coder Buddy - Ollama Server Startup Script (Port 11500)
REM This script starts Ollama on port 11500 for the Coder Buddy project

echo.
echo ========================================
echo  🚀 Coder Buddy - Ollama Server
echo ========================================
echo.
echo Starting Ollama on port 11500...
echo.

REM Set Ollama to run on port 11500
set OLLAMA_HOST=127.0.0.1:11500

REM Start Ollama
ollama serve

REM If Ollama is not installed or command not found, show error
if errorlevel 1 (
    echo.
    echo ❌ Error: Ollama not found or failed to start
    echo.
    echo Make sure Ollama is installed from: https://ollama.ai/
    echo.
    pause
)
