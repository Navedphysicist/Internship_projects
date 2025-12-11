# Milestone 14: Create app.py - Part 2 (Processing and Display)

## Problem Statement

Complete `app.py` by adding the processing logic, results display, and download feature. Add your own creative styling!

---

## Estimated Time

25 to 30 minutes

---

## Objectives

1. Add a button to trigger plan generation
2. Validate input and call the processing function
3. Display results (health metrics, workout plan, diet plan)
4. Add download functionality
5. Add your creative styling

---

## Instructions

### Step 1: Sync with Main Branch

```bash
git checkout main
git pull origin main
```

### Step 2: Create a New Branch

```bash
git checkout -b milestone-14-app-part2
```

### Step 3: Add Processing Logic

1. Create a button to generate the fitness plan
2. Validate that the fitness goal is not empty
3. Show a loading indicator while processing
4. Call your `process_fitness_plan` function
5. Handle any errors

**Note:** The activity level from dropdown needs to be converted to the format your tool expects (e.g., "Moderately Active" → "moderately_active")

### Step 4: Display Results

Display the three outputs:
1. Health Metrics
2. 7-Day Workout Plan
3. 7-Day Diet Plan

**Be creative!** Design your own layout and styling. You can:
- Use different colors for different sections
- Add custom CSS
- Use any Streamlit components you like
- Make it look professional and user-friendly

### Step 5: Add Download Feature

Allow users to download their complete fitness plan as a text file.

---

## Expected Output

When the user clicks the generate button:

1. **Loading state** appears while processing

2. **Health Metrics** displayed:
```
Based on the calculations:

BMI Analysis:
- Your BMI is 22.86
- Category: Normal weight
- This indicates a healthy weight for your height

BMR (Basal Metabolic Rate):
- Your BMR is 1,680 calories per day
- This is the energy your body needs at complete rest

Daily Calorie Target:
- For your goal to lose weight: 2,104 calories per day
- This includes a 500 calorie deficit for gradual weight loss
```

3. **Workout Plan** displayed with 7 days of exercises

4. **Diet Plan** displayed with 7 days of meals

5. **Download button** that saves all content to a file

---

## Add Your Creativity!

This is your chance to make the app unique. Consider:
- Your own color scheme
- Custom styling for the plans
- Unique layout arrangements
- Any additional features you want to add
- Make it visually appealing!

The output functionality matters, but the design is up to you!

---

## Requirements Checklist

- [ ] Generate button works
- [ ] Input validation works
- [ ] Loading indicator shown
- [ ] Processing function called correctly
- [ ] Health metrics displayed
- [ ] Workout plan displayed
- [ ] Diet plan displayed
- [ ] Download button works
- [ ] Error handling implemented
- [ ] Your own styling applied

---

## Pull Request Instructions

1. Stage app.py
2. Commit with message like "Milestone 14 - app.py Part 2: Processing and display"
3. Push your branch
4. Create a Pull Request
5. Merge to main

---

## Final Submission

Verify complete app.py is visible on GitHub.
