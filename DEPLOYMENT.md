# Deployment Guide

This application can be deployed easily to multiple platforms. Choose the one that best fits your needs.

## 🚀 Easiest Option: Railway.app

**Why:** Similar to Heroku, auto-deploys from GitHub, free $5 credit/month

### Steps:
1. Go to [railway.app](https://railway.app) → Sign up with GitHub
2. Create new project → "Deploy from GitHub repo"
3. Select your repository
4. Railway auto-configures everything (detects Flask, uses gunicorn)
5. Add environment variables:
   - Go to Variables tab
   - Add `YOUTUBE_API_KEY=your_api_key_here`
6. Deploy! (Automatic on each push)
7. Get your URL from the project dashboard

**No credit card needed for $5 credit activation.**

---

## 📦 Free Option: Render.com

**Why:** Completely free tier, auto-deploy from GitHub, no credit card

### Steps:
1. Go to [render.com](https://render.com) → Create account
2. Create new Web Service
3. Connect GitHub repository
4. Settings:
   - **Name:** youtube-analytics-app
   - **Runtime:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Plan:** Free
5. Add environment: `YOUTUBE_API_KEY=your_key`
6. Deploy!

⚠️ **Note:** Free tier spins down after 15 min of inactivity

---

## 🐍 Simplest for Python: PythonAnywhere

**Why:** Python-specific, easiest setup, includes free tier

### Steps:
1. Go to [pythonanywhere.com](https://www.pythonanywhere.com) → Create account
2. Upload code via GitHub or ZIP
3. New Web App → Select Flask + Python 3.10
4. Edit WSGI configuration to point to `app.py`
5. Add environment variables in Web App settings
6. Reload and go live

---

## 🖥️ Self-Hosted: DigitalOcean (Cheapest paid)

**Why:** Most control, $4-6/month, great for production

### Quick Setup:
```bash
# Create a Droplet (Ubuntu 22.04)
# SSH into it, then:
git clone https://github.com/your-username/youtube-analytics-app.git
cd youtube-analytics-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export YOUTUBE_API_KEY=your_key
gunicorn app:app --bind 0.0.0.0:8000
```

Then use Nginx as reverse proxy and PM2 to keep it running.

---

## 🔧 Environment Variables Required

All deployments need this variable set:
```
YOUTUBE_API_KEY=your_youtube_api_key
```

Get it from: [Google Cloud Console](https://console.cloud.google.com/)

---

## ✅ Deployment Checklist

- [ ] Push code to GitHub
- [ ] Create account on chosen platform
- [ ] Connect GitHub repository
- [ ] Set `YOUTUBE_API_KEY` environment variable
- [ ] Configure to run: `gunicorn app:app`
- [ ] Deploy
- [ ] Test the live URL

---

## 📊 Quick Comparison

| Platform | Free? | Credit Card | Setup Time | Best For |
|----------|-------|------------|-----------|----------|
| Railway.app | $5/mo | No | 2 min | Production-ready |
| Render.com | Yes | No | 3 min | Hobby projects |
| PythonAnywhere | Yes | No | 5 min | Learning |
| DigitalOcean | $4/mo | Yes | 10 min | Full control |
| Heroku | No | Yes | 2 min | Legacy users |

---

## 🔍 Monitor Your Deployment

After deploying:
1. Check logs in platform dashboard
2. Test API: `POST /api/search-channels` with body `{"query":"NASA"}`
3. Check home page loads at root URL
4. Monitor sentiment analysis routes work

---

## 💡 Pro Tips

- Use Railway.app for easiest production deployment
- Use Render.com if you don't want to provide payment info
- Always test locally first with `python3 app.py`
- Keep `.env` files SECRET, never commit API keys
- Use environment variables for all secrets

---

## Need Help?

1. Check platform documentation
2. Verify `requirements.txt` has all dependencies
3. Ensure `YOUTUBE_API_KEY` is properly set
4. Check app runs locally: `python3 app.py`
5. Review logs in platform dashboard