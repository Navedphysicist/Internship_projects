# Milestone 6: Generate Workout and Diet Plans

## Problem Statement

Create prompt templates and parallel chains to generate personalized 7-day workout and diet plans using the health metrics.

---

## Estimated Time

25 to 30 minutes

---

## Objectives

1. Create a workout plan prompt template
2. Create a diet plan prompt template
3. Build chains using the pipe operator
4. Use parallel execution to generate both plans at once

---

## Instructions

### Step 1: Create Workout Prompt Template

Create a prompt template that asks for a 7-day workout plan.

Include in the prompt:
- Health metrics
- Weight goal
- Activity level
- Fitness goal
- Format instructions (headings, bullet points, etc.)

### Step 2: Create Diet Prompt Template

Create a prompt template that asks for a 7-day diet plan.

Include in the prompt:
- Health metrics
- Weight goal
- Activity level
- Fitness goal
- Format instructions

### Step 3: Build the Chains

Create chains using the pipe operator:
```
prompt | llm | output_parser
```

### Step 4: Run in Parallel

Use `RunnableParallel` to run both chains at the same time.

### Step 5: Invoke and Get Results

Call the parallel chains with your data and get both plans.

---

## Sample Output

**Workout Plan:**
```
Day 1: Upper Body
- Push-ups: 3 sets x 10 reps
- Dumbbell rows: 3 sets x 12 reps
...

Day 2: Cardio
- Running: 30 minutes
...
```

**Diet Plan:**
```
Day 1:
Breakfast: Oatmeal with fruits (350 cal)
Lunch: Grilled chicken salad (450 cal)
Dinner: Salmon with vegetables (500 cal)
...
```

---

## Requirements Checklist

- [ ] Workout prompt template created
- [ ] Diet prompt template created
- [ ] Chains built using pipe operator
- [ ] RunnableParallel used for parallel execution
- [ ] Both plans generated successfully

---

## Final Submission

Verify both workout and diet plans are generated.

No GitHub submission for this milestone.
