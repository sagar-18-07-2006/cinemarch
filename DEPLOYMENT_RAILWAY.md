# Deploy CineMatch on Railway.app (Recommended)

Railway has excellent Python support and is easier than Vercel for this project.

## Prerequisites
- GitHub account with repository
- Railway account (free tier available)

## Step 1: Create GitHub Repository

```bash
cd /home/sagar/Downloads/k/CINEEMATCH-main
git init
git add .
git commit -m "Initial commit: CineMatch"
git remote add origin https://github.com/yourusername/cineematch.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy on Railway

### Option A: Railway Dashboard (Easiest)
1. Go to https://railway.app
2. Sign in with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your `cineematch` repository
5. Railway auto-detects `requirements.txt` and deploys automatically

### Option B: Railway CLI
```bash
npm install -g @railway/cli
railway login
cd /home/sagar/Downloads/k/CINEEMATCH-main
railway init
railway up
```

## Step 3: Configure Environment

Railway automatically creates environment variables. Set custom ones:

In Railway Dashboard → Variables:
```
FLASK_ENV=production
DATASET_PATH=./imdb_dataset.csv
MODEL_PATH=./tfidf_model.pkl
```

## Step 4: Access Your App

Railway provides a URL like: `https://cineematch-production.up.railway.app`

## Deployment Architecture for Railway

```
Railway Single Deployment:
├── Flask Backend (Port 8000)
│   ├── /api/recommend
│   ├── /api/health
│   └── Static files for frontend
└── Served via Gunicorn
```

Since Railway is Python-native, we'll modify the approach:

### Updated Architecture for Railway

Create a single Flask app that serves both frontend (static) and API:

```bash
# Install production server
pip install gunicorn
```

## Production Deployment File

Create `app_railway.py` (optimized for Railway):

```python
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity
import os

app = Flask(__name__, static_folder='frontend/out', static_url_path='/')
CORS(app)

# Load model on startup
df = pd.read_csv('imdb_dataset.csv')
with open('tfidf_model.pkl', 'rb') as f:
    vectorizer = pickle.load(f)
tfidf_matrix = vectorizer.transform(df['feature_soup'].fillna(''))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    query = data.get('query', '').strip()
    
    matches = df[df['title'].str.lower().str.contains(query.lower(), na=False)]
    if matches.empty:
        return jsonify({'source': None, 'recommendations': []})
    
    source = matches.iloc[0]
    idx = df.index.get_loc(source.name)
    
    similarities = cosine_similarity(tfidf_matrix[idx], tfidf_matrix)[0]
    top_idx = similarities.argsort()[-11:-1][::-1]
    
    recs = [
        {
            'title': df.iloc[i]['title'],
            'similarity': float(similarities[i]),
            'year': df.iloc[i].get('year'),
            'genres': df.iloc[i].get('genres'),
        }
        for i in top_idx if i != idx
    ]
    
    return jsonify({
        'source': source.to_dict(),
        'recommendations': recs
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

## Step 5: Add Procfile for Railway

Create `Procfile`:
```
web: gunicorn app_railway:app
```

## Monitoring

Check logs in real-time:
```bash
railway logs --follow
```

## Pricing

Railway Free Tier:
- $5/month credit
- Perfect for small projects like CineMatch
- Includes ~500 hours of compute time

## Comparison: Vercel vs Railway

| Feature | Vercel | Railway |
|---------|--------|---------|
| Python Support | Limited (functions only) | Excellent (full support) |
| Setup Time | Medium | Fast |
| File Size Limit | 250MB | 1GB |
| Cost | Free for frontend | $5/month free tier |
| Cold Start | 2-5s | 1-3s |
| **Recommended** | ❌ | ✅ |

## Next Steps

After deployment:
1. Test the API: `curl https://your-railway-url/api/health`
2. Share the URL with others
3. Monitor performance in Railway dashboard
4. Scale if needed
