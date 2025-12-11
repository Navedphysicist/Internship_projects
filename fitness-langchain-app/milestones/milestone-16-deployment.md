# Milestone 16: Deploy to Streamlit Cloud

## Problem Statement

Deploy your Streamlit application to Streamlit Cloud so it can be accessed online.

---

## Estimated Time

20 to 25 minutes

---

## Objectives

1. Prepare the repository for deployment
2. Connect to Streamlit Cloud
3. Configure secrets
4. Deploy the application
5. Test the deployed app

---

## Instructions

### Step 1: Prepare Repository

Make sure your GitHub repository has:
- app.py (main file)
- requirements.txt
- tools.py
- chains.py

**Important:** Do NOT commit your .env file!

### Step 2: Go to Streamlit Cloud

1. Visit [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account

### Step 3: Create New App

1. Click "New app"
2. Select your repository
3. Select the branch (main)
4. Set main file path: `app.py`

### Step 4: Configure Secrets

Before deploying, add your API key:

1. Click "Advanced settings"
2. Go to "Secrets" section
3. Add your secret in TOML format:

```toml
GOOGLE_API_KEY = "your_actual_api_key_here"
```

### Step 5: Deploy

Click "Deploy" and wait for the deployment to complete.

This may take a few minutes.

### Step 6: Test Deployed App

Once deployed:
1. Open your app URL
2. Test all features:
   - Enter values
   - Generate plan
   - Download plan
3. Share the URL with others to test

---

## Expected Output

- Your app is live at a URL like: `https://your-app-name.streamlit.app`
- All features work the same as local version
- Others can access and use your app

---

## Common Deployment Issues

| Issue | Solution |
|-------|----------|
| Module not found | Check requirements.txt has all packages |
| API key error | Verify secrets are configured correctly |
| App crashes | Check Streamlit Cloud logs for errors |
| Slow loading | First load may take time, subsequent loads faster |

---

## Requirements Checklist

- [ ] Repository is ready (all files committed)
- [ ] Connected to Streamlit Cloud
- [ ] Secrets configured with API key
- [ ] App deployed successfully
- [ ] App URL works
- [ ] All features work on deployed version

---

## Final Submission

Save your deployed app URL - you'll need it for the final submission!

Your app URL: `https://_____________________.streamlit.app`

