# Milestone 13: Create app.py - Part 1 (Setup and Inputs)

## Problem Statement

Create the first part of `app.py` - set up the Streamlit app, validate API key, and create input fields for user data.

---

## Estimated Time

20 to 25 minutes

---

## Objectives

1. Create app.py with imports and setup
2. Configure the page
3. Validate API key
4. Create input fields for all user data

---

## Instructions

### Step 1: Sync with Main Branch

```bash
git checkout main
git pull origin main
```

### Step 2: Create a New Branch

```bash
git checkout -b milestone-13-app-part1
```

### Step 3: Create app.py

Create a new file `app.py` in the project root.

### Step 4: Add Imports and Setup

Import necessary modules:
- Streamlit
- os (for environment variables)
- dotenv (to load .env file)
- Your process_fitness_plan function from chains

Load environment variables.

### Step 5: Configure Page

Set up the Streamlit page with a title.

### Step 6: Add Page Header

Display a title and description for your application.

### Step 7: Validate API Key

- Get the API key from environment variables
- If not found, show an error and stop the app

### Step 8: Create Input Fields

Create input fields for:
- Height (in meters)
- Weight (in kg)
- Age (in years)
- Gender (dropdown)
- Weight Goal (dropdown with: Lose Weight, Gain Weight, Maintain Weight)
- Activity Level (dropdown with all 5 levels)
- Fitness Goal (text input)

**Be creative with your layout!** Organize the inputs in a way that looks good to you.

---

## Expected Output

When you run `streamlit run app.py`:
- Page loads with your title
- All input fields are visible and functional
- Dropdowns show correct options

---

## Requirements Checklist

- [ ] app.py file created
- [ ] All imports added
- [ ] Environment variables loaded
- [ ] Page configured with title
- [ ] Header/title displayed
- [ ] API key validation works
- [ ] All 7 input fields created
- [ ] Dropdowns have correct options

---

## Pull Request Instructions

1. Stage app.py
2. Commit with message like "Milestone 13 - app.py Part 1: Setup and inputs"
3. Push your branch
4. Create a Pull Request
5. Merge to main

---

## Final Submission

Verify app.py with inputs is visible on GitHub.
