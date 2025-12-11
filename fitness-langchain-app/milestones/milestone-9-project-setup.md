# Milestone 9: Project Setup

## Problem Statement

Set up the project structure for the Streamlit application including virtual environment, requirements file, and environment variables.

---

## Estimated Time

15 to 20 minutes

---

## Objectives

1. Create a Python virtual environment
2. Create a requirements.txt file
3. Install dependencies
4. Set up environment variables

---

## Instructions

### Step 1: Sync with Main Branch

```bash
git checkout main
git pull origin main
```

### Step 2: Create a New Branch

```bash
git checkout -b milestone-9-project-setup
```

### Step 3: Create Virtual Environment

Create and activate a Python virtual environment.

### Step 4: Create requirements.txt

List all packages needed for:
- Web UI framework
- LangChain framework
- Google Gemini integration
- Environment variable loading
- Markdown processing

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Create .env File

Create a `.env` file with your API key:
```
GOOGLE_API_KEY=your_api_key_here
```

Make sure `.gitignore` includes `.env`

---

## Expected Output

Project structure:
```
your-project/
├── README.md
├── fitness_demo.ipynb
├── .gitignore
├── .env              (not committed)
├── venv/             (not committed)
└── requirements.txt  (new)
```

---

## Requirements Checklist

- [ ] Virtual environment created
- [ ] requirements.txt file created
- [ ] All packages installed without errors
- [ ] .env file created with API key
- [ ] .env is NOT committed

---

## Pull Request Instructions

1. Stage only `requirements.txt`
2. Commit with a meaningful message
3. Push your branch
4. Create a Pull Request
5. Merge to main

---

## Final Submission

Verify requirements.txt is visible on GitHub and .env is NOT visible.
