# Deployment Guide - Production Setup

This guide covers deploying Coder Buddy to production environments.

## Pre-Deployment Checklist

- [ ] Backend API tested and working
- [ ] Frontend builds successfully
- [ ] All environment variables configured
- [ ] OpenAI API key is valid and has sufficient credits
- [ ] Database backups configured (if using database)
- [ ] SSL/HTTPS certificates prepared
- [ ] Security headers configured

## Environment-Specific Configurations

### Production Environment Variables

**Backend (.env)**:
```
OLLAMA_BASE_URL=http://ollama-service:11434
OLLAMA_MODEL=mistral
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=https://yourdomain.com
MAX_EXECUTION_TIME=15
SANDBOX_ENABLED=true
```

**Frontend (.env.local)**:
```
VITE_API_URL=https://api.yourdomain.com/api/v1
```

## Backend Deployment

### Option 1: Heroku Deployment

1. **Create Procfile** in `backend/`:
```
web: gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --timeout 60
```

2. **Create runtime.txt** in `backend/`:
```
python-3.11.0
```

3. **Deploy**:
```bash
heroku create your-app-name
heroku config:set OPENAI_API_KEY=your-key
git push heroku main
```

### Option 2: Docker Deployment

**With Ollama:**

1. **Create Dockerfile** in `backend/`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1
ENV OLLAMA_BASE_URL=http://ollama:11434

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

2. **Create docker-compose.yml**:
```yaml
version: '3.8'
services:
  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama

  coder-buddy:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OLLAMA_BASE_URL=http://ollama:11434
    depends_on:
      - ollama

volumes:
  ollama_data:
```

3. **Build and run**:
```bash
docker-compose up
```

### Option 3: AWS EC2 Deployment

1. **Launch EC2 instance** (Ubuntu 20.04 LTS)

2. **Install dependencies**:
```bash
sudo apt-get update
sudo apt-get install python3.11 python3-pip python3-venv nginx
```

3. **Clone repository and setup**:
```bash
git clone your-repo.git coder-buddy
cd coder-buddy/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

4. **Create systemd service** `/etc/systemd/system/coder-buddy.service`:
```ini
[Unit]
Description=Coder Buddy API
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/coder-buddy/backend
Environment="PATH=/home/ubuntu/coder-buddy/backend/venv/bin"
ExecStart=/home/ubuntu/coder-buddy/backend/venv/bin/gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 127.0.0.1:8000

[Install]
WantedBy=multi-user.target
```

5. **Start service**:
```bash
sudo systemctl start coder-buddy
sudo systemctl enable coder-buddy
```

6. **Configure Nginx** as reverse proxy:
```nginx
server {
    listen 80;
    server_name api.yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Frontend Deployment

### Option 1: Vercel (Recommended for Next.js-like apps)

```bash
npm install -g vercel
vercel
```

### Option 2: Netlify

1. **Build frontend**:
```bash
cd frontend
npm run build
```

2. **Deploy** using Netlify CLI or drag-and-drop `dist` folder

3. **Set environment variables** in Netlify dashboard:
```
VITE_API_URL=https://api.yourdomain.com/api/v1
```

### Option 3: AWS S3 + CloudFront

1. **Build frontend**:
```bash
npm run build
```

2. **Upload to S3**:
```bash
aws s3 sync dist/ s3://your-bucket-name/
```

3. **Configure CloudFront** for HTTPS and caching

### Option 4: GitHub Pages

1. **Update vite.config.ts**:
```typescript
export default defineConfig({
  base: '/coder-buddy/',
  // ... rest of config
})
```

2. **Build and push**:
```bash
npm run build
git add dist/
git commit -m "Deploy"
git push
```

## Production Security

### API Security

1. **Enable HTTPS only**
2. **Add rate limiting**:
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
```

3. **Add authentication** (JWT, API keys):
```python
from fastapi.security import HTTPBearer, HTTPAuthCredentials

security = HTTPBearer()

@app.post("/api/v1/solve")
async def solve_problem(problem: ProblemRequest, credentials: HTTPAuthCredentials = Depends(security)):
    # Verify token
    pass
```

4. **Set security headers**:
```python
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(TrustedHostMiddleware, allowed_hosts=["yourdomain.com"])
```

### Environment Security

1. **Never commit .env files**
2. **Use secrets management**:
   - AWS Secrets Manager
   - HashiCorp Vault
   - Azure Key Vault
3. **Rotate API keys regularly**
4. **Monitor API usage** for abuse

## Monitoring & Logging

### Backend Monitoring

```python
import logging
from pythonjsonlogger import jsonlogger

# Setup JSON logging
logHandler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter()
logHandler.setFormatter(formatter)
logger = logging.getLogger()
logger.addHandler(logHandler)
```

### Frontend Monitoring

Add error tracking:
```typescript
import * as Sentry from "@sentry/react";

Sentry.init({
  dsn: "YOUR_SENTRY_DSN",
  environment: "production"
});
```

### Uptime Monitoring

Use services like:
- Uptime Robot
- Pingdom
- New Relic
- DataDog

## Performance Optimization

### Backend

1. **Add caching**:
```python
from cachetools import TTLCache

cache = TTLCache(maxsize=100, ttl=3600)
```

2. **Use async operations** (already implemented in FastAPI)

3. **Add database** for solution history

### Frontend

1. **Enable gzip compression** in Nginx/server
2. **Minify assets** (automatic in `npm run build`)
3. **Use CDN** for static assets
4. **Lazy load components**

## Scaling

### Horizontal Scaling

Use load balancer (AWS ELB, Nginx) to distribute traffic:
```
Client → Load Balancer → Backend 1, 2, 3...
```

### Database Scaling

Add database for persistent storage:
```python
from sqlalchemy import create_engine

engine = create_engine("postgresql://user:pass@db:5432/coder_buddy")
```

### Caching

Implement Redis for faster responses:
```python
import redis

r = redis.Redis(host='localhost', port=6379, db=0)
```

## Disaster Recovery

1. **Backup database** regularly
2. **Document deployment process**
3. **Test recovery procedures**
4. **Keep detailed logs** for debugging
5. **Setup CI/CD** for automated deployments

## Continuous Integration/Deployment

### GitHub Actions Example

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy to Production
on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy backend
        run: |
          ssh user@server "cd coder-buddy && git pull && ./deploy.sh"
      - name: Deploy frontend
        run: |
          npm run build
          # Upload to CDN/S3
```

## Health Checks

Implement comprehensive health checks:

```python
@app.get("/health/detailed")
async def detailed_health():
    return {
        "backend": "healthy",
        "database": check_db(),
        "openai_api": check_openai(),
        "version": "1.0.0"
    }
```

## Troubleshooting Production Issues

| Issue | Solution |
|-------|----------|
| High latency | Check API rate limits, enable caching, scale horizontally |
| Memory leaks | Profile code, check for unclosed connections |
| Token limit errors | Reduce context size, implement pagination |
| CORS errors in production | Verify CORS_ORIGINS setting matches frontend domain |

## Cost Optimization

**Using Ollama is already free!** No API costs like OpenAI or Claude.

1. **No API costs** - Ollama runs locally
2. **Minimal infrastructure** - Low RAM/CPU requirements
3. **Scalable** - Add more Ollama instances for load balancing
4. **Flexible models** - Switch between models without cost
5. **Monitor usage** - No quotas or rate limits to worry about

## Support & Maintenance

1. **Monitor error rates** and patterns
2. **Update dependencies** regularly
3. **Security patches** immediately
4. **User feedback** loop
5. **Performance metrics** dashboard

---

For questions or issues, refer to the main [README.md](README.md) or check the logs.
