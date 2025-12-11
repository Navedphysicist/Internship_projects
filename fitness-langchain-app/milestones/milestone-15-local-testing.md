# Milestone 15: Run and Test Locally

## Problem Statement

Run the complete Streamlit application locally and test all features to ensure everything works correctly.

---

## Estimated Time

15 to 20 minutes

---

## Objectives

1. Verify project structure
2. Run the application locally
3. Test all features
4. Fix any issues found

---

## Instructions

### Step 1: Verify Project Structure

Your project should have:
```
your-project/
├── README.md
├── fitness_demo.ipynb
├── .gitignore
├── .env              (not committed)
├── venv/             (not committed)
├── requirements.txt
├── tools.py
├── chains.py
└── app.py
```

### Step 2: Verify Environment

1. Activate your virtual environment
2. Check .env file has your API key
3. Verify all packages are installed

### Step 3: Run the Application

```bash
streamlit run app.py
```

The app should open at `http://localhost:8501`

### Step 4: Test All Features

#### Test 1: Page Load
- Does the page load without errors?
- Is your title displayed?
- Are all input fields visible?

#### Test 2: Input Fields
Test each input:
- Height: Try 1.75
- Weight: Try 70
- Age: Try 30
- Gender: Select both options
- Weight Goal: Try all three options
- Activity Level: Try different levels
- Fitness Goal: Type a goal

#### Test 3: Validation
- Leave fitness goal empty and click generate
- Should show an error message

#### Test 4: Plan Generation
Enter complete values and generate:
- Loading indicator should appear
- Health metrics should display
- Workout plan should display
- Diet plan should display

#### Test 5: Download
- Click download button
- File should download
- Open file and verify content

#### Test 6: Different Scenarios
Test with different combinations:
- Male vs Female
- Lose vs Gain vs Maintain weight
- Different activity levels
- Different fitness goals

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | `pip install -r requirements.txt` |
| API key not found | Check .env file exists with GOOGLE_API_KEY |
| Import error | Check file names match imports |
| Port in use | `streamlit run app.py --server.port 8502` |

---

## Requirements Checklist

- [ ] App starts without errors
- [ ] All input fields work
- [ ] Validation works
- [ ] Plan generation works
- [ ] All three outputs display
- [ ] Download works
- [ ] Different inputs produce different results

---

## Final Submission

Make sure the app runs correctly before proceeding to deployment.

No GitHub submission for this milestone - just testing.

