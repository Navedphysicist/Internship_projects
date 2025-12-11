# Milestone 12: Create chains.py - Part 2 (Plan Generation)

## Problem Statement

Complete `chains.py` by adding the workout and diet plan generation using parallel chains.

---

## Estimated Time

20 to 25 minutes

---

## Objectives

1. Add prompt templates for workout and diet plans
2. Create chains using the pipe operator
3. Use parallel execution
4. Return all results as a dictionary

---

## Instructions

### Step 1: Sync with Main Branch

```bash
git checkout main
git pull origin main
```

### Step 2: Create a New Branch

```bash
git checkout -b milestone-12-chains-part2
```

### Step 3: Add More Imports

Add imports for:
- ChatPromptTemplate
- StrOutputParser
- RunnableParallel

### Step 4: Create Prompt Templates

Create two prompt templates:

1. **Workout Prompt** - Ask for a 7-day workout plan
   - Include health metrics, weight goal, activity level, fitness goal
   - Ask for structured format with days and exercises

2. **Diet Prompt** - Ask for a 7-day diet plan
   - Include health metrics, weight goal, activity level, fitness goal
   - Ask for structured format with meals and calories

### Step 5: Build and Execute Chains

1. Create workout chain: prompt | llm | parser
2. Create diet chain: prompt | llm | parser
3. Use RunnableParallel to run both simultaneously
4. Invoke with the required data

### Step 6: Return Results

Return a dictionary with:
- health_metrics
- workout_plan
- diet_plan

---

## Sample Output

The function should return a dictionary like:

```python
{
    "health_metrics": "Based on the calculations:\n\n**BMI Analysis:**\n- Your BMI is 22.86\n- Category: Normal weight...",
    
    "workout_plan": """## 7-Day Workout Plan

### Day 1: Upper Body Strength
- **Warm-up:** 5 minutes jumping jacks
- **Push-ups:** 3 sets × 12 reps
- **Dumbbell rows:** 3 sets × 10 reps each arm
- **Shoulder press:** 3 sets × 10 reps
- **Plank:** 3 sets × 30 seconds
- **Cool-down:** 5 minutes stretching

### Day 2: Cardio & Core
- **Warm-up:** 5 minutes light jogging
- **Running/Jogging:** 25 minutes at moderate pace
- **Bicycle crunches:** 3 sets × 15 reps
- **Mountain climbers:** 3 sets × 20 reps
- **Russian twists:** 3 sets × 20 reps
- **Cool-down:** 5 minutes stretching

### Day 3: Lower Body
- **Warm-up:** 5 minutes dynamic stretches
- **Squats:** 4 sets × 12 reps
- **Lunges:** 3 sets × 10 reps each leg
- **Calf raises:** 3 sets × 15 reps
- **Glute bridges:** 3 sets × 12 reps
- **Cool-down:** 5 minutes stretching

### Day 4: Active Recovery
- Light walking: 30 minutes
- Yoga or stretching: 20 minutes

### Day 5: Full Body HIIT
- **Circuit (3 rounds):**
  - Burpees: 10 reps
  - Jump squats: 15 reps
  - Push-ups: 12 reps
  - High knees: 30 seconds
  - Rest: 1 minute between rounds

### Day 6: Upper Body & Cardio
- **Warm-up:** 5 minutes
- **Pull-ups/Assisted pull-ups:** 3 sets × 8 reps
- **Dips:** 3 sets × 10 reps
- **Cycling or Swimming:** 20 minutes
- **Cool-down:** 5 minutes

### Day 7: Rest Day
- Complete rest or light stretching
- Focus on hydration and nutrition""",

    "diet_plan": """## 7-Day Diet Plan (Target: ~2,100 calories/day)

### Day 1
**Breakfast (400 cal):**
- Oatmeal with banana and almonds
- 1 boiled egg
- Green tea

**Lunch (550 cal):**
- Grilled chicken breast (150g)
- Brown rice (1 cup)
- Steamed broccoli
- Mixed salad with olive oil dressing

**Dinner (500 cal):**
- Baked salmon (150g)
- Quinoa (1 cup)
- Roasted vegetables

**Snacks (250 cal):**
- Greek yogurt with berries
- Handful of mixed nuts

### Day 2
**Breakfast (420 cal):**
- Whole grain toast with avocado
- Scrambled eggs (2)
- Orange juice

**Lunch (530 cal):**
- Turkey sandwich on whole wheat
- Side salad
- Apple

**Dinner (480 cal):**
- Lean beef stir-fry
- Brown rice
- Mixed vegetables

**Snacks (270 cal):**
- Protein smoothie
- Carrot sticks with hummus

[... continues for Days 3-7 ...]"""
}
```

---

## Requirements Checklist

- [ ] Additional imports added
- [ ] Workout prompt template created
- [ ] Diet prompt template created
- [ ] Chains built with pipe operator
- [ ] RunnableParallel used
- [ ] Function returns dictionary with all three results

---

## Pull Request Instructions

1. Stage chains.py
2. Commit with message like "Milestone 12 - chains.py Part 2: Plan generation"
3. Push your branch
4. Create a Pull Request
5. Merge to main

---

## Final Submission

Verify complete chains.py is visible on GitHub.
