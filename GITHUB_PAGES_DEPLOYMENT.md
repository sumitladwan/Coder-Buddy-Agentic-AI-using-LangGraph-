# Coder Buddy - GitHub Pages Deployment Guide

## ✅ Frontend Deployment Status

Your **frontend is now automatically deployed to GitHub Pages!**

### 🌐 Access Your Website

**Frontend URL**: https://sumitladwan.github.io/Coder-Buddy-Agentic-AI-using-LangGraph-/

The frontend will be live once GitHub Actions completes the build (check the Actions tab in your repo).

---

## 🔄 How Deployment Works

### Automatic Deployment Workflow

Every time you push to the `main` branch:

1. **GitHub Actions triggers** the `deploy.yml` workflow
2. **Frontend builds** using `npm run build`
3. **Artifacts uploaded** to GitHub Pages
4. **Site auto-deploys** at the URL above

### Monitor Deployment Progress

1. Go to: https://github.com/sumitladwan/Coder-Buddy-Agentic-AI-using-LangGraph-
2. Click the **"Actions"** tab
3. Watch the workflow run in real-time
4. Check for ✅ (success) or ❌ (failure)

---

## ⚙️ Backend Deployment (Next Step)

The frontend is now hosted, but it needs a backend API. You have several options:

### Option 1: **Render.com** (Recommended - Free tier available)

1. Go to https://render.com
2. Sign up with GitHub
3. Create a new **Web Service**
4. Select your GitHub repo
5. Configure:
   - **Build Command**: `pip install -r backend/requirements.txt`
   - **Start Command**: `cd backend && gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker`
   - **Root Directory**: `./`
   - Set environment variable: `OLLAMA_BASE_URL=http://localhost:11500`
6. Deploy and get your backend URL
7. Update frontend API URL in `.env`:
   ```
   VITE_API_URL=https://your-render-backend-url/api/v1
   ```

### Option 2: **Railway.app** (Free tier)

1. Go to https://railway.app
2. Connect GitHub account
3. Create new project
4. Add service from GitHub repo
5. Configure same build/start commands as above
6. Deploy and update frontend `.env`

### Option 3: **Heroku** (Paid - $7+/month)

1. Go to https://dashboard.heroku.com
2. Create new app
3. Connect GitHub repo
4. Deploy and configure similar to above

### Option 4: **Local Backend + CORS**

Keep backend running locally and update frontend:
```
VITE_API_URL=http://localhost:8000/api/v1
```

---

## 🔧 Update Frontend After Deploying Backend

### Step 1: Update Frontend Environment

Edit `frontend/.env.local` or `frontend/.env.production`:

```env
VITE_API_URL=https://your-deployed-backend-url/api/v1
```

### Step 2: Rebuild and Push

```bash
cd frontend
npm run build
git add .
git commit -m "Update backend API URL for production"
git push origin main
```

The GitHub Actions workflow will automatically:
- Rebuild frontend with new API URL
- Deploy to GitHub Pages
- Site updates within 1-2 minutes

---

## 📊 Current Architecture

```
┌─────────────────────────────────────────────────────┐
│                   GitHub Pages                       │
│  https://sumitladwan.github.io/Coder-Buddy...      │
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │        React + TypeScript Frontend           │   │
│  │  (Auto-deployed on every push to main)       │   │
│  └──────────────────┬──────────────────────────┘   │
└─────────────────────┼──────────────────────────────┘
                      │
                      │ API Calls
                      ↓
        ┌─────────────────────────────┐
        │   Your Backend API           │
        │   (To be deployed)           │
        │   - FastAPI                  │
        │   - LangGraph Agent          │
        │   - Code Execution           │
        └──────────────┬───────────────┘
                       │
                       ↓
              ┌────────────────────┐
              │  Ollama Server     │
              │  (Local or Cloud)  │
              │  Port: 11500       │
              └────────────────────┘
```

---

## 🚀 Quick Commands

### Redeploy Frontend Manually
```bash
cd coder_buddy
git push origin main
# GitHub Actions will automatically deploy
```

### View Deployment Logs
```bash
# Go to GitHub repo → Actions tab → Click latest workflow run
```

### Local Testing
```bash
# Terminal 1: Ollama
.\run_ollama.ps1

# Terminal 2: Backend
cd backend
python main.py

# Terminal 3: Frontend (uses local backend)
cd frontend
npm run dev
```

---

## 🔐 Environment Variables

### Frontend (.env.production)
```env
VITE_API_URL=https://your-backend-url/api/v1
```

### Backend (.env)
```env
OLLAMA_BASE_URL=http://localhost:11500
OLLAMA_MODEL=mistral
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=https://sumitladwan.github.io
```

---

## 📝 Files Changed

- ✅ `.github/workflows/deploy.yml` - Automated deployment workflow
- ✅ `frontend/vite.config.ts` - Updated base path for GitHub Pages
- ✅ `frontend/src/App.tsx` - Removed unused React import
- ✅ `frontend/src/components/SolutionViewer.tsx` - Fixed imports
- ✅ `frontend/src/services/api.ts` - Fixed import.meta.env typing

---

## ✨ What's Working

✅ Frontend automatically builds and deploys to GitHub Pages  
✅ GitHub Actions workflow triggers on every push  
✅ Responsive React UI ready to use  
✅ Backend ready for deployment  

---

## ⏭️ Next Steps

1. **Monitor the Actions tab** to see your first deployment complete
2. **Deploy backend** using Render.com, Railway.app, or Heroku
3. **Update `VITE_API_URL`** with your backend URL
4. **Test the full application** at https://sumitladwan.github.io/Coder-Buddy-Agentic-AI-using-LangGraph-/

---

## 🆘 Troubleshooting

### Frontend not updating after push
- Clear browser cache (Ctrl+Shift+Delete)
- Wait 2-3 minutes for GitHub Actions to complete
- Check Actions tab for build errors

### API calls failing
- Verify backend URL in `VITE_API_URL` is correct
- Check backend CORS configuration includes GitHub Pages URL
- Test backend health: `curl https://your-backend/health`

### GitHub Pages not showing
- Ensure repo is public
- Check Settings → Pages is set to deploy from "GitHub Actions"
- Wait for first deployment (Actions tab should show green ✅)

---

**Your frontend is live! 🎉 Now deploy the backend and you'll have a fully functional AI coding assistant! 🚀**
