# Deployment Guide for Fitness AI Assistant - Streamlit Cloud

This guide covers deploying your Streamlit application to Streamlit Cloud.

## Prerequisites

- Google Gemini API Key ([Get one here](https://makersuite.google.com/app/apikey))
- GitHub account
- Code pushed to a GitHub repository

## Step-by-Step Deployment

### Step 1: Push Your Code to GitHub

If you haven't already, push your code to a GitHub repository:

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/your-repo.git
git push -u origin main
```

**Important:** Make sure your `.gitignore` file includes `.env` so your API key is not committed to the repository.

### Step 2: Go to Streamlit Cloud

1. Visit [Streamlit Cloud](https://streamlit.io/cloud)
2. Sign in with your GitHub account
3. Click "New app" button

### Step 3: Configure Your App

1. **Select Repository:**
   - Choose your GitHub repository from the dropdown
   - Select the branch (usually `main` or `master`)

2. **Set Main File Path:**
   - Enter: `app.py`

3. **Optional Configuration:**
   - Python version: Default (3.11) is fine
   - Advanced settings: Usually not needed

### Step 4: Add Your API Key (Secrets)

1. In the app settings, click on "Secrets" tab
2. Add your secret in TOML format:

```toml
GOOGLE_API_KEY = "your_actual_api_key_here"
```

Or as a simple key-value pair:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

**Important:** Replace `your_actual_api_key_here` with your actual Google Gemini API key.

### Step 5: Deploy

1. Click "Deploy" button
2. Wait for the build to complete (usually 1-2 minutes)
3. Your app will be live at: `https://your-app-name.streamlit.app`

## Post-Deployment

### Access Your App

Once deployed, you can:
- Access your app via the provided URL
- Share the URL with others
- The app will automatically redeploy when you push changes to your GitHub repository

### Updating Your App

1. Make changes to your code locally
2. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Update app"
   git push
   ```
3. Streamlit Cloud will automatically detect the changes and redeploy

## File Structure Requirements

Your repository should have this structure:

```
fitness-langchain-app/
├── app.py                 # Main Streamlit application
├── chains.py              # LangChain chains and agent logic
├── tools.py               # Health metrics calculation tool
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file (must include .env)
└── README.md             # Documentation
```

## Environment Variables

The app uses environment variables that are set in Streamlit Cloud secrets:

- `GOOGLE_API_KEY`: Your Google Gemini API key (required)

## Troubleshooting

### Common Issues:

1. **"GOOGLE_API_KEY not found"**
   - Check that you've added the secret in Streamlit Cloud
   - Verify the key name is exactly `GOOGLE_API_KEY`
   - Make sure you saved the secrets after adding them

2. **"Module not found"**
   - Ensure `requirements.txt` includes all dependencies:
     - langchain
     - langchain-google-genai
     - langchain-core
     - streamlit
     - python-dotenv
     - markdown

3. **Build fails**
   - Check the build logs in Streamlit Cloud
   - Verify Python version compatibility
   - Ensure all files are committed to GitHub

4. **App crashes on load**
   - Check the app logs in Streamlit Cloud
   - Verify your API key is valid
   - Check that all imports are correct

## Security Best Practices

1. **Never commit `.env` file** - Always use Streamlit Cloud secrets
2. **Never hardcode API keys** - Always use environment variables
3. **Use secrets management** - Streamlit Cloud provides secure secret storage

## Additional Resources

- [Streamlit Cloud Documentation](https://docs.streamlit.io/streamlit-cloud)
- [Streamlit Cloud Secrets](https://docs.streamlit.io/streamlit-cloud/get-started/deploy-an-app/connect-to-data-sources/secrets-management)
- [Google Gemini API](https://makersuite.google.com/app/apikey)

## Support

If you encounter issues:
1. Check the Streamlit Cloud logs
2. Verify your `requirements.txt` includes all dependencies
3. Ensure your API key is valid and active
4. Check the [Streamlit Community Forum](https://discuss.streamlit.io/)
