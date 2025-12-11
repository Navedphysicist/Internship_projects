# Milestone 3: Complete Health Metrics Tool

## Problem Statement

Enhance your BMI tool to create a complete health metrics tool that calculates BMI, BMR (Basal Metabolic Rate), and Maintenance Calories.

---

## Estimated Time

20 to 25 minutes

---

## Objectives

1. Add BMR calculation to your tool
2. Add Maintenance Calories calculation
3. Handle different activity levels
4. Adjust calories based on weight goal

---

## Instructions

### Step 1: Update the Function Parameters

Your tool should now accept:
- height (meters)
- weight (kg)
- age (years)
- gender (male/female)
- activity level
- weight goal

### Step 2: Add BMR Calculation

Use the Mifflin-St Jeor equation:

**For Males:**
```
BMR = (10 × weight in kg) + (6.25 × height in cm) - (5 × age) + 5
```

**For Females:**
```
BMR = (10 × weight in kg) + (6.25 × height in cm) - (5 × age) - 161
```

### Step 3: Calculate Maintenance Calories

Multiply BMR by activity factor:

| Activity Level | Factor |
|----------------|--------|
| Sedentary | 1.2 |
| Lightly Active | 1.375 |
| Moderately Active | 1.55 |
| Very Active | 1.725 |
| Extra Active | 1.9 |

### Step 4: Adjust for Weight Goal

- Lose weight: subtract 500 calories
- Gain weight: add 500 calories
- Maintain: no change

### Step 5: Update Docstring

Update the docstring to describe all parameters and the return value.

---

## Sample Output

```
BMI: 22.86, Category: Normal
BMR: 1680 calories per day
Maintenance Calories to lose weight: 2104 calories per day
```

---

## Requirements Checklist

- [ ] Function accepts all 6 parameters
- [ ] All parameters have type hints
- [ ] Docstring describes all parameters
- [ ] BMI calculation works correctly
- [ ] BMR calculation works for both genders
- [ ] Activity factor is applied correctly
- [ ] Weight goal adjustment works
- [ ] Returns formatted string with all metrics

---

## Final Submission

Verify the tool runs without errors and produces correct output for different inputs.

No GitHub submission for this milestone.
