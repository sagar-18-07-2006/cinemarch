# 🚀 CineMatch Deployment Checklist

Use this checklist to ensure everything is ready before deploying.

## ✅ Pre-Deployment Checks

### Local Setup
- [ ] Python 3.9+ installed: `python --version`
- [ ] Node.js 18+ installed: `node --version`
- [ ] Git installed: `git --version`
- [ ] Project cloned/downloaded locally

### Model Building
- [ ] Run `python movie_analysis.py` to generate `tfidf_model.pkl`
- [ ] Verify `tfidf_model.pkl` exists in root directory (~50-100MB)
- [ ] Verify `imdb_dataset.csv` exists (~200-300MB)

### Code Verification
- [ ] Frontend builds: `cd frontend && npm install && npm run build`
- [ ] Backend starts: `python api/index.py` (should start without errors)
- [ ] API responds: `curl http://localhost:8000/api/health`
- [ ] Frontend loads: `http://localhost:3000` opens successfully

### Git Setup
- [ ] Git repo initialized: `git init`
- [ ] All files added: `git add .`
- [ ] Initial commit made: `git commit -m "Initial commit"`
- [ ] Remote added: `git remote add origin https://...`
- [ ] Pushed to GitHub: `git push -u origin main`

---

## 🎯 Choose Platform

### Railway (✅ RECOMMENDED)
- [ ] GitHub account created
- [ ] Repository pushed to GitHub
- [ ] Read `DEPLOYMENT_RAILWAY.md`
- [ ] Run `./deploy-railway.sh` or follow manual steps
- [ ] Test live URL
- [ ] Bookmark Railway dashboard

### Vercel
- [ ] GitHub account created
- [ ] Repository pushed to GitHub  
- [ ] Vercel CLI installed: `npm install -g vercel`
- [ ] Read `DEPLOYMENT_VERCEL.md`
- [ ] Run `./deploy-vercel.sh` or use Vercel dashboard
- [ ] Set environment variables in Vercel
- [ ] Test live URL
- [ ] Bookmark Vercel dashboard

### Render
- [ ] GitHub account created
- [ ] Repository pushed to GitHub
- [ ] Create `Procfile`: `web: gunicorn app_railway:app`
- [ ] Connect GitHub repo on Render dashboard
- [ ] Deploy
- [ ] Test live URL

---

## 🧪 Post-Deployment Testing

### API Endpoints
- [ ] `https://your-url/api/health` returns `{"status": "ok"}`
- [ ] Search works: Try searching for "Game of Thrones"
- [ ] Recommendations load: Check for 10 results
- [ ] Similarity scores show: Each card shows 0-100%
- [ ] Chart displays: Interactive bar chart visible

### UI/UX
- [ ] Netflix dark theme loads correctly
- [ ] Search bar responsive on mobile
- [ ] Recommendation cards display properly
- [ ] Filter dropdown works
- [ ] IMDb links open correctly

### Performance
- [ ] First request completes in <10 seconds
- [ ] Subsequent requests < 2 seconds
- [ ] No JavaScript console errors
- [ ] Images load (if applicable)
- [ ] Chart renders without errors

---

## 📊 Monitoring & Maintenance

### Daily
- [ ] Check application responds
- [ ] Monitor for errors in platform dashboard

### Weekly
- [ ] Review API logs for errors
- [ ] Check cold start performance
- [ ] Verify data freshness

### Monthly
- [ ] Update dependencies
- [ ] Review platform cost
- [ ] Backup model files

---

## 🔧 Troubleshooting Guide

### Issue: Build fails
- Check: All files committed to git
- Check: `tfidf_model.pkl` exists locally
- Check: `imdb_dataset.csv` exists locally
- Solution: Run local build first to verify

### Issue: API returns 500 error
- Check: Model loads correctly locally
- Check: CSV file is accessible
- Check: Python version compatibility
- Check: Platform logs for error details

### Issue: Frontend won't load
- Check: Environment variables set correctly
- Check: Backend API URL is accessible
- Check: Browser console for errors
- Check: Network tab for failed requests

### Issue: Cold start > 15 seconds
- Normal for first request!
- Subsequent requests should be <2s
- Consider warming up with scheduled tasks

---

## 📝 Documentation

Files you should review:
- [ ] `DEPLOYMENT.md` — Overall guide
- [ ] Platform-specific guide (Railway/Vercel/Render)
- [ ] `README.md` — Project overview
- [ ] `SETUP_COMPLETE.md` — What was done

---

## 🎉 Success Indicators

Your deployment is successful when:
✅ Application loads at your URL  
✅ Search returns results  
✅ Recommendations display correctly  
✅ No console errors  
✅ API responds quickly  
✅ Can share URL with others  

---

## 💡 Tips for Success

1. **Build locally first** — Test everything works before deploying
2. **Check platform logs** — Most issues visible in platform dashboard
3. **Start with Railway** — Easiest for Python projects
4. **Test thoroughly** — Try multiple searches
5. **Share your success** — Show others your app!

---

## 🚀 You're Ready!

Follow the platform-specific guide and deploy your app.

**Questions?** Check the troubleshooting section or re-read the relevant guide.

**Good luck!** 🎬
