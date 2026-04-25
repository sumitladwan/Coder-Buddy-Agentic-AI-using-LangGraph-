# Ollama Setup Guide - Running Coder Buddy Locally

## What is Ollama?

Ollama is an open-source LLM inference engine that allows you to run large language models locally on your computer. **No API costs, completely free!**

- **Free**: No API costs or monthly subscriptions
- **Private**: All data stays on your machine
- **Offline**: Works without internet connection
- **Fast**: Optimized inference engine

## Installation

### Step 1: Download Ollama

Visit: https://ollama.ai/

- **macOS**: Download from website (Apple Silicon & Intel)
- **Linux**: Run install script
- **Windows**: Download installer (currently in preview)

### Step 2: Install

Follow the platform-specific instructions:
- **macOS**: Drag to Applications folder
- **Linux**: Follow on-screen instructions
- **Windows**: Run the installer

### Step 3: Verify Installation

Open terminal/command prompt and run:
```bash
ollama --version
```

## Getting Started with Ollama

### Step 1: Download a Model

Models are downloaded once and cached locally. Choose based on your needs:

**Fastest (5-7GB RAM needed):**
```bash
ollama pull mistral
```
Great for quick responses, good quality.

**Balanced (8-13GB RAM needed):**
```bash
ollama pull llama2
ollama pull neural-chat
```
Good balance of speed and quality.

**Best Quality (16GB+ RAM needed):**
```bash
ollama pull llama2:13b
ollama pull dolphin-mixtral
```
Slower but better responses.

**Code Specialized:**
```bash
ollama pull codellama
```
Optimized for programming problems.

### Step 2: Start Ollama Server

The Ollama service usually runs in the background automatically. To manually start:

**macOS/Linux:**
```bash
ollama serve
```

**Windows:**
Ollama runs as a background service. To verify it's running:
```bash
curl http://localhost:11434
```

### Step 3: Test It

Run your first completion:
```bash
ollama run mistral "What is 2+2?"
```

You should see a response!

## Using with Coder Buddy

### Configuration

Edit `backend/.env`:
```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=mistral
```

### Common Configurations

**For fastest responses:**
```
OLLAMA_MODEL=mistral
```

**For best code solutions:**
```
OLLAMA_MODEL=codellama
```

**For balanced performance:**
```
OLLAMA_MODEL=neural-chat
```

## Model Recommendations

### By Use Case

| Use Case | Model | Size | Speed | Quality |
|----------|-------|------|-------|---------|
| **Fast responses** | mistral | 7B | ⚡⚡⚡ | ⭐⭐⭐ |
| **Code problems** | codellama | 7B | ⚡⚡ | ⭐⭐⭐⭐ |
| **General purpose** | neural-chat | 7B | ⚡⚡⚡ | ⭐⭐⭐ |
| **Better quality** | llama2:13b | 13B | ⚡⚡ | ⭐⭐⭐⭐ |
| **Best quality** | dolphin-mixtral | 8x7B | ⚡ | ⭐⭐⭐⭐⭐ |

### By Hardware

**Laptop/Limited RAM (4-8GB):**
```bash
ollama pull mistral
```

**Decent PC (8-16GB RAM):**
```bash
ollama pull neural-chat
# or
ollama pull codellama
```

**High-end PC (16GB+ RAM):**
```bash
ollama pull llama2:13b
# or
ollama pull dolphin-mixtral
```

## Common Commands

### List Downloaded Models
```bash
ollama list
```

### Pull a Model
```bash
ollama pull mistral
```

### Remove a Model
```bash
ollama rm mistral
```

### Start Server
```bash
ollama serve
```

### Run Direct Inference
```bash
ollama run mistral "Your prompt here"
```

### Show Model Info
```bash
ollama show mistral
```

## Troubleshooting

### Issue: "Connection refused" error

**Cause**: Ollama server not running

**Solution**:
```bash
# Start Ollama server
ollama serve
```

### Issue: "Model not found"

**Cause**: Model not downloaded

**Solution**:
```bash
# Download the model
ollama pull mistral
```

### Issue: Slow responses

**Cause**: Model too large for your hardware

**Solution**:
- Use a smaller model (e.g., mistral instead of llama2:13b)
- Close other applications
- Increase available RAM
- Use GPU if available

### Issue: Out of memory

**Cause**: Model needs more RAM than available

**Solution**:
- Use a smaller model
- Close other applications
- Add swap space (Linux/Mac)

### Issue: Ollama not starting on Windows

**Cause**: Service not running

**Solution**:
- Restart your computer
- Check Windows Services (services.msc)
- Reinstall Ollama

## Performance Tips

### 1. Model Selection
- Smaller models are faster
- Larger models have better quality
- Choose based on your hardware

### 2. Running Coder Buddy
- Only run Ollama server when needed
- Close background applications
- Disable unnecessary browser extensions

### 3. Monitor Usage
```bash
# On Linux/Mac, monitor resource usage
top
# or for detailed GPU stats
nvidia-smi
```

## Advanced Configuration

### Use GPU Acceleration

**NVIDIA GPU:**
Ollama automatically detects NVIDIA GPUs. Make sure CUDA is installed.

**Apple Metal:**
Ollama automatically uses Metal on Apple Silicon.

**AMD GPU:**
Currently in development, check Ollama docs.

### Change Ollama Port

By default, Ollama runs on `localhost:11434`. To change:

**Environment Variable:**
```bash
OLLAMA_HOST=0.0.0.0:8000 ollama serve
```

Then update `backend/.env`:
```
OLLAMA_BASE_URL=http://localhost:8000
```

## Storage Location

Models are stored in different locations:

**macOS:**
```
~/.ollama/models
```

**Linux:**
```
~/.ollama/models
```

**Windows:**
```
C:\Users\<username>\.ollama\models
```

To move models to a different location, set environment variable:
```
OLLAMA_MODELS=/path/to/models
```

## Network Configuration

### Local Network Access

To allow other machines to access Ollama:

```bash
OLLAMA_HOST=0.0.0.0:11434 ollama serve
```

Then from another machine:
```
OLLAMA_BASE_URL=http://[machine-ip]:11434
```

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Model download stalled | Kill process, try again: `ollama pull mistral` |
| Very slow responses | Use smaller model or upgrade hardware |
| Model not responding | Restart `ollama serve` |
| CPU maxed out | Use GPU acceleration if available |
| Disk space full | Remove unused models: `ollama rm model_name` |

## Next Steps

1. **Install Ollama** from https://ollama.ai/
2. **Pull a model**: `ollama pull mistral`
3. **Start server**: `ollama serve`
4. **Setup Coder Buddy** (update `.env` if needed)
5. **Run backend**: `python main.py`
6. **Open frontend**: `http://localhost:5173`

## Resources

- **Ollama Website**: https://ollama.ai/
- **Ollama GitHub**: https://github.com/jmorganca/ollama
- **Available Models**: https://ollama.ai/library
- **Documentation**: https://github.com/jmorganca/ollama/blob/main/README.md

## Comparison: Ollama vs Cloud APIs

| Feature | Ollama | OpenAI GPT-4 | Claude API |
|---------|--------|------------|------------|
| **Cost** | Free | $$$$ | $$$$ |
| **Privacy** | 100% Local | Cloud | Cloud |
| **Speed** | Depends on HW | Fast | Fast |
| **Quality** | Good-Excellent | Excellent | Excellent |
| **Offline** | Yes | No | No |
| **Setup** | Easy | Need API key | Need API key |

## Conclusion

Ollama gives you the power of AI on your local machine, completely free and private. Perfect for learning, development, and experimentation!

**Start using Ollama with Coder Buddy today and never pay for API calls again! 🚀**
