# Deploy Social Pulse to Streamlit Cloud (Free!)

## 🚀 Quick Deployment Guide

### Step 1: Prepare Your Repository

#### 1.1 Initialize Git (if not already done)
```bash
git init
git add .
git commit -m "Initial commit: Social Pulse sentiment analysis platform"
```

#### 1.2 Create GitHub Repository
1. Go to https://github.com/new
2. Name it: `social-pulse` (or any name you like)
3. Make it **Public** (required for free Streamlit Cloud)
4. **Don't** initialize with README (you already have one)
5. Click "Create repository"

#### 1.3 Push to GitHub
```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/social-pulse.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy to Streamlit Cloud

#### 2.1 Go to Streamlit Cloud
1. Visit: https://share.streamlit.io
2. Click **"Sign in"** (top right)
3. Sign in with your **GitHub account**
4. Authorize Streamlit to access your repositories

#### 2.2 Deploy Your App
1. Click **"New app"** button
2. Fill in the form:
   - **Repository**: Select `YOUR_USERNAME/social-pulse`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - **App URL**: Choose a custom URL (e.g., `your-name-social-pulse`)

3. Click **"Deploy!"**

#### 2.3 Wait for Deployment
- Streamlit will install dependencies from `requirements.txt`
- This takes 2-5 minutes
- You'll see a build log

#### 2.4 Success! 🎉
- Your app is now live at: `https://your-app-name.streamlit.app`
- Share this URL with anyone!

## 📋 Complete Step-by-Step Commands

### Option A: Using HTTPS (Recommended for beginners)
```bash
# 1. Initialize git
git init

# 2. Add all files
git add .

# 3. Commit
git commit -m "Initial commit: Social Pulse platform"

# 4. Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/social-pulse.git

# 5. Push to GitHub
git branch -M main
git push -u origin main
```

### Option B: Using SSH (If you have SSH keys set up)
```bash
# 1. Initialize git
git init

# 2. Add all files
git add .

# 3. Commit
git commit -m "Initial commit: Social Pulse platform"

# 4. Add remote (replace YOUR_USERNAME)
git remote add origin git@github.com:YOUR_USERNAME/social-pulse.git

# 5. Push to GitHub
git branch -M main
git push -u origin main
```

## 🔧 Troubleshooting

### Issue: "git: command not found"
**Solution**: Install Git
- Windows: Download from https://git-scm.com/download/win
- Mac: `brew install git`
- Linux: `sudo apt-get install git`

### Issue: "Permission denied" when pushing
**Solution**: 
1. Make sure you're logged into GitHub
2. Use HTTPS instead of SSH
3. Or set up SSH keys: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### Issue: "Repository not found"
**Solution**: 
1. Make sure the repository exists on GitHub
2. Check the URL is correct
3. Make sure you have access to the repository

### Issue: Streamlit deployment fails
**Solution**:
1. Check that `requirements.txt` is in the root directory
2. Make sure `app.py` is in the root directory
3. Check the build logs for specific errors
4. Ensure all dependencies are listed in `requirements.txt`

## 🎯 Quick Checklist

Before deploying, ensure:
- [ ] All files are committed to git
- [ ] Repository is pushed to GitHub
- [ ] Repository is **public** (for free tier)
- [ ] `app.py` is in the root directory
- [ ] `requirements.txt` is in the root directory
- [ ] No sensitive data (API keys, passwords) in code

## 🌟 After Deployment

### Share Your App
Your app will be live at: `https://your-app-name.streamlit.app`

Share it:
- On LinkedIn
- In your portfolio
- With potential employers
- On Twitter/Reddit
- In your resume

### Monitor Your App
- View logs in Streamlit Cloud dashboard
- Check analytics (visitors, usage)
- Update by pushing to GitHub (auto-deploys!)

### Update Your App
```bash
# Make changes to your code
git add .
git commit -m "Update: description of changes"
git push

# Streamlit Cloud will automatically redeploy!
```

## 💡 Pro Tips

### 1. Custom Domain (Optional)
You can use a custom domain with Streamlit Cloud:
- Go to app settings
- Add your custom domain
- Update DNS records

### 2. Environment Variables
If you need API keys:
1. Go to app settings in Streamlit Cloud
2. Click "Secrets"
3. Add your secrets in TOML format:
```toml
API_KEY = "your-key-here"
```

### 3. Optimize for Performance
Add to your code:
```python
@st.cache_data(ttl=600)  # Cache for 10 minutes
def load_data():
    return expensive_operation()
```

### 4. Add a Custom Favicon
Create `.streamlit/config.toml`:
```toml
[browser]
favicon = "🚀"

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
```

## 📊 Streamlit Cloud Limits (Free Tier)

- **Apps**: Unlimited public apps
- **Resources**: 1 GB RAM per app
- **Compute**: Shared CPU
- **Storage**: Limited to app size
- **Bandwidth**: Generous limits

**Perfect for portfolios and demos!**

## 🎓 Video Tutorial

If you prefer video:
1. Streamlit's official guide: https://docs.streamlit.io/streamlit-community-cloud/get-started
2. YouTube: Search "Deploy Streamlit app to cloud"

## 🆘 Need Help?

- Streamlit Docs: https://docs.streamlit.io
- Community Forum: https://discuss.streamlit.io
- GitHub Issues: https://github.com/streamlit/streamlit/issues

## 🎉 Success!

Once deployed, you'll have:
- ✅ Live URL to share
- ✅ Automatic updates on git push
- ✅ Free hosting
- ✅ HTTPS enabled
- ✅ Professional portfolio piece

**Now go show the world what you've built!** 🚀

---

## Quick Reference Card

```bash
# One-time setup
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/social-pulse.git
git push -u origin main

# Then go to: https://share.streamlit.io
# Click "New app" → Select your repo → Deploy!

# Future updates
git add .
git commit -m "Your update message"
git push
# App auto-updates!
```

**Your app will be live at**: `https://your-name-social-pulse.streamlit.app`
