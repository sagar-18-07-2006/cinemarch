# CineMatch Vercel Deployment Guide

## Prerequisites
- Python 3.9+
- Node.js 18+
- Vercel CLI: `npm i -g vercel`
- Git repository initialized

## Steps to Deploy

### 1. **Prepare the Repository**
```bash
cd /home/sagar/Downloads/k/CINEEMATCH-main
git init
git add .
git commit -m "Initial commit"
```

### 2. **Install Vercel CLI**
```bash
npm install -g vercel
```

### 3. **Pre-build the Model (Local)**
Before deployment, ensure `tfidf_model.pkl` exists:
```bash
python movie_analysis.py  # This generates the pickle file
```

### 4. **Push to GitHub**
```bash
git remote add origin https://github.com/yourusername/cineematch.git
git push -u origin main
```

### 5. **Deploy to Vercel**
Option A: Using Vercel Dashboard
- Go to https://vercel.com
- Click "New Project"
- Import from GitHub repository
- Set environment variables:
  - `NEXT_PUBLIC_API_URL=https://yourdomain.vercel.app/api`
- Deploy

Option B: Using Vercel CLI
```bash
vercel --prod
```

### 6. **Environment Variables**
Set in Vercel Dashboard → Settings → Environment Variables:
```
NEXT_PUBLIC_API_URL=https://cineematch-YOUR-ID.vercel.app/api
```

## Deployment Structure

```
cineematch/
├── frontend/                 (Next.js App - Vercel Frontend)
│   ├── app/
│   │   ├── page.js
│   │   ├── layout.js
│   │   ├── globals.css
│   │   └── components/
│   ├── package.json
│   └── next.config.js
├── api/                      (Python API - Vercel Functions)
│   ├── handler.py            (Serverless function)
│   └── index.py              (Flask dev server)
├── imdb_dataset.csv          (Data file)
├── tfidf_model.pkl           (Pre-built model)
├── vercel.json               (Vercel config)
└── requirements.txt
```

## Important Notes

⚠️ **File Size Limits:**
- Vercel deployment package: 250 MB max
- Check size: `du -sh .`
- If over limit, use git-lfs for CSV/PKL files

⚠️ **Cold Start Performance:**
- First request loads the model (~2-5 seconds)
- Subsequent requests are fast

⚠️ **Python Runtime:**
- Vercel Python support is via serverless functions
- Ensure all dependencies in `requirements.txt`
- No streaming data to Vercel

## Local Testing

### Test Frontend
```bash
cd frontend
npm install
npm run dev
# Visit http://localhost:3000
```

### Test API
```bash
pip install -r requirements.txt
python api/index.py
# Visit http://localhost:8000/api/health
```

## Monitoring & Debugging

- Vercel Dashboard: https://vercel.com/dashboard
- Logs: `vercel logs` or via dashboard
- Real-time: `vercel logs --follow`

## Troubleshooting

**Issue: "Module not found" error**
- Ensure all files are committed to git
- Check `vercel.json` has correct paths

**Issue: API timeout (>10 seconds)**
- Model loading takes time on cold start
- Consider pre-warming with scheduled functions

**Issue: 413 Payload Too Large**
- Dataset too large for serverless
- Solution: Use Railway/Render instead

## Alternative: Use Railway Instead

If Vercel causes issues, Railway has better Python support:

```bash
railway login
railway init
railway up
```

See DEPLOYMENT_RAILWAY.md for details.
