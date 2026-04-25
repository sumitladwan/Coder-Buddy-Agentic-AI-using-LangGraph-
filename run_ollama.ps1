# Coder Buddy - Ollama Server Startup Script (Port 11500)
# This script starts Ollama on port 11500 for the Coder Buddy project

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  🚀 Coder Buddy - Ollama Server" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting Ollama on port 11500..." -ForegroundColor Yellow
Write-Host ""

# Set Ollama to run on port 11500
$env:OLLAMA_HOST = "127.0.0.1:11500"

# Start Ollama
try {
    ollama serve
}
catch {
    Write-Host ""
    Write-Host "❌ Error: Ollama not found or failed to start" -ForegroundColor Red
    Write-Host ""
    Write-Host "Make sure Ollama is installed from: https://ollama.ai/" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
}
