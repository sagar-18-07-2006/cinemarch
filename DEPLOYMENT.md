# 🚀 CineMatch Deployment Guide

This project has been restructured for cloud deployment. Choose your platform below.

## 📋 Project Structure

```
cineematch/
├── frontend/                    # Next.js React App (Deployed on Vercel/Railway)
│   ├── app/
│   │   ├── page.js             # Main search page
│   │   ├── layout.js
│   │   ├── globals.css         # Netflix dark theme
│   │   └── components/
│   │       ├── SearchBar.js
│   │       ├── SourceCard.js
│   │       ├── RecommendationCards.js
│   │       └── SimilarityChart.js
│   ├── package.json
│   ├── next.config.js
│   └── tailwind.config.js
│
├── api/                         # Python API (Flask + Serverless)
│   ├── handler.py              # Vercel serverless function
│   └── index.py                # Flask dev/production server
│
├── imdb_dataset.csv            # Movie database (~20k titles)
├── tfidf_model.pkl             # Pre-built ML model (binary)
├── requirements.txt            # Python dependencies
├── requirements-api.txt        # API-only dependencies
│
├── DEPLOYMENT_VERCEL.md        # Vercel setup guide
├── DEPLOYMENT_RAILWAY.md       # Railway setup guide (RECOMMENDED)
├── deploy-vercel.sh            # Auto-deploy script
└── deploy-railway.sh           # Auto-deploy script
```

---

## 🎯 Deployment Comparison

| | **Vercel** | **Railway** | **Render** |
|---|---|---|---|
| **Python Support** | Limited (functions only) | ✅ Excellent | ✅ Good |
| **Setup Difficulty** | Medium | Easy | Easy |
| **Cold Start** | 2-5s | 1-3s | 1-2s |
| **File Size** | 250MB | 1GB | Unlimited |
| **Best For** | Next.js apps | Python backends | General purpose |
| **Free Tier** | ✅ $15/month credit | ✅ $5/month | ✅ $7/month |
| **Recommendation** | 2nd choice | **🏆 1st choice** | 3rd choice |

---

## 🚀 Quick Start: Railway (Recommended)

**Why Railway?**
- Built for Python
- Simpler deployment
- Better cold start
- Generous free tier

### Step 1: Prerequisites
```bash
# Install Node.js: https://nodejs.org
# Install Git: https://git-scm.com

# Verify
node --version
git --version
```

### Step 2: Prepare Code
```bash
cd /home/sagar/Downloads/k/CINEEMATCH-main
git init
git add .
git commit -m "Initial: CineMatch"
git remote add origin https://github.com/yourusername/cineematch.git
git push -u origin main
```

### Step 3: Deploy to Railway

**Option A: Automatic Script**
```bash
chmod +x deploy-railway.sh
./deploy-railway.sh
```

**Option B: Manual Steps**
```bash
npm install -g @railway/cli
railway login
railway init
railway up
```

### Step 4: Get Your URL
Railway provides a public URL instantly. Share it and enjoy!

---

## ⚡ Quick Start: Vercel

### Prerequisites
```bash
npm install -g vercel
```

### Deploy
```bash
chmod +x deploy-vercel.sh
./deploy-vercel.sh
```

**Note:** First time may take 2-5s (cold start), subsequent requests are fast.

---

## 📦 Local Development

### Frontend Only
```bash
cd frontend
npm install
npm run dev
# Open http://localhost:3000
```

### Backend Only
```bash
pip install -r requirements.txt
python api/index.py
# API at http://localhost:8000/api/recommend
```

### Full Stack (Development)
```bash
# Terminal 1: Backend
python api/index.py

# Terminal 2: Frontend
cd frontend && npm run dev

# Open http://localhost:3000
```

---

## 🔑 Environment Variables

No special setup needed! The app auto-configures based on deployment platform.

For custom API URL in frontend:
```bash
NEXT_PUBLIC_API_URL=https://your-backend-url/api
```

---

## 🐛 Troubleshooting

### Issue: "Module not found" on deploy
**Solution:** Ensure all files committed to git
```bash
git status
git add missing-file
git commit -m "Add missing file"
git push
```

### Issue: API timeout (>10s on first request)
**Solution:** Normal! Cold start loads the ML model. Subsequent requests are fast.

### Issue: 413 Payload Too Large
**Solution:** 
- If using Vercel: switch to Railway (no size limits for this case)
- Check CSV isn't duplicated in deployment

### Issue: CORS errors in browser
**Solution:** Backend CORS is already configured. Check:
```bash
# Backend should return headers:
# Access-Control-Allow-Origin: *
# Access-Control-Allow-Methods: GET, POST, OPTIONS
```

---

## 📊 Monitoring

### Railway Dashboard
```bash
railway dashboard
```

### Vercel Dashboard
- https://vercel.com/dashboard
- Click your project for logs and metrics

### Real-time Logs
```bash
# Railway
railway logs --follow

# Vercel
vercel logs
```

---

## 💡 Performance Tips

1. **Cache the model:** Already done! `tfidf_model.pkl` loads on server startup
2. **Use CDN:** Both platforms include free CDN
3. **Optimize images:** Already using CSS for UI (no heavy images)
4. **Monitor cold starts:** Track in platform dashboard

---

## 🔄 CI/CD (Auto-Deploy)

Both platforms auto-deploy when you push to main branch.

```bash
git add .
git commit -m "Update features"
git push origin main
# Deployed automatically! ✅
```

---

## 📚 Additional Resources

- [Railway Docs](https://docs.railway.app)
- [Vercel Docs](https://vercel.com/docs)
- [Next.js Docs](https://nextjs.org/docs)
- [Flask Docs](https://flask.palletsprojects.com)

---

## 💬 Support

Having issues? Check:
1. [DEPLOYMENT_RAILWAY.md](DEPLOYMENT_RAILWAY.md) for Railway
2. [DEPLOYMENT_VERCEL.md](DEPLOYMENT_VERCEL.md) for Vercel
3. Platform dashboards for error logs
4. GitHub Issues for community help

---

## 📈 Next Steps After Deployment

✅ Your app is live!

1. **Share the URL** with friends
2. **Monitor performance** in dashboard
3. **Optimize if needed** based on metrics
4. **Add features** and redeploy with `git push`

🎉 Happy deploying!
