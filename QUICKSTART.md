# 🎬 CineMatch — Quick Reference Card

## 📋 What's New

Your Streamlit app has been converted to a **Next.js + Python API** stack, ready for cloud deployment.

```
OLD: Streamlit (Desktop-only)  →  NEW: Next.js + Flask (Web + Mobile)
```

---

## 🚀 Deploy in 3 Steps

### Step 1: Build & Test Locally
```bash
# Build the ML model
python movie_analysis.py

# Install & start backend
pip install -r requirements.txt
python api/index.py

# (In another terminal) Install & start frontend
cd frontend && npm install && npm run dev

# Test at http://localhost:3000
```

### Step 2: Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/cineematch.git
git push -u origin main
```

### Step 3: Deploy to Railway (or Vercel)
```bash
# Option A: Automatic
chmod +x deploy-railway.sh
./deploy-railway.sh

# Option B: Manual (see DEPLOYMENT.md)
```

---

## 📁 Project Layout

| Directory | Purpose |
|-----------|---------|
| `frontend/` | Next.js React app (UI) |
| `api/` | Python Flask backend |
| `imdb_dataset.csv` | 20,000 movies database |
| `tfidf_model.pkl` | Pre-trained ML model |
| `DEPLOYMENT.md` | 👈 Start here for deployment |

---

## 🔑 Key Files

### Frontend
- `frontend/app/page.js` — Main search UI
- `frontend/app/components/SearchBar.js` — Search input
- `frontend/app/components/SourceCard.js` — Movie details
- `frontend/app/components/RecommendationCards.js` — Results
- `frontend/app/components/SimilarityChart.js` — Chart

### Backend
- `api/index.py` — Flask development server
- `api/handler.py` — Vercel serverless function

### Config
- `vercel.json` — Vercel configuration
- `next.config.js` — Next.js config
- `requirements-api.txt` — Python dependencies

### Guides
- `DEPLOYMENT.md` — Complete guide
- `DEPLOYMENT_RAILWAY.md` — Railway setup
- `DEPLOYMENT_VERCEL.md` — Vercel setup
- `DEPLOYMENT_CHECKLIST.md` — Pre-deploy checklist

---

## 🎯 Next: Read This File

**👉 [DEPLOYMENT.md](DEPLOYMENT.md)**

It has everything you need:
- Platform comparison
- Step-by-step setup for Railway, Vercel, Render
- Troubleshooting guide
- Post-deployment testing

---

## 💡 Quick Facts

| | |
|---|---|
| **Frontend Tech** | Next.js 14 + React 18 + Tailwind |
| **Backend Tech** | Python Flask + scikit-learn |
| **Database** | CSV with 20,000 titles |
| **ML Model** | TF-IDF + Cosine Similarity |
| **Deployment** | Railway (recommended) or Vercel |
| **Cold Start** | 1-5 seconds (first request) |
| **Setup Time** | ~2 minutes |

---

## 🚀 Platform Recommendation

| Use Case | Platform |
|----------|----------|
| **First time?** | 🏆 Railway.app |
| **Next.js focused?** | ✅ Vercel |
| **General purpose?** | ✅ Render |

Railway is easiest for this Python + Next.js combo.

---

## 📊 What You Get

✅ Live web app at your own URL  
✅ Mobile-friendly UI  
✅ Netflix dark theme  
✅ AI recommendations  
✅ Interactive charts  
✅ Search filtering  
✅ Shareable link  

---

## 🎓 Learning Resources

- [Next.js Docs](https://nextjs.org/docs)
- [Flask Docs](https://flask.palletsprojects.com)
- [Railway Docs](https://docs.railway.app)
- [Vercel Docs](https://vercel.com/docs)

---

## 🆘 Help!

1. **Confused about deployment?** → Read `DEPLOYMENT.md`
2. **Error during setup?** → Check `DEPLOYMENT_CHECKLIST.md`
3. **Platform-specific issues?** → See platform-specific guide
4. **Local development issues?** → Verify steps in `DEPLOYMENT.md`

---

## ✨ Ready? 

**Next step:** Open [DEPLOYMENT.md](DEPLOYMENT.md)

🎬 Happy deploying!
