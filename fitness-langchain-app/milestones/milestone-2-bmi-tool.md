# Milestone 2: Create BMI Calculation Tool

## Problem Statement

Create a simple LangChain tool that calculates BMI (Body Mass Index) based on height and weight. This is your first tool that will be used by an AI agent.

---

## Estimated Time

15 to 20 minutes

---

## Objectives

1. Create a function that calculates BMI
2. Use the `@tool` decorator to make it a LangChain tool
3. Add proper documentation (docstring)
4. Test the tool with sample inputs

---

## Instructions

### Step 1: Import the Tool Decorator

Import `tool` from `langchain_core.tools`

### Step 2: Create the BMI Tool

Create a function that:
- Accepts height (in meters) and weight (in kg)
- Calculates BMI using the formula
- Determines the BMI category
- Returns a formatted string

**BMI Formula:**
```
BMI = weight (kg) / height (m)²
```

**BMI Categories:**
| BMI Range | Category |
|-----------|----------|
| < 18.5 | Underweight |
| 18.5 - 24.9 | Normal |
| 25 - 29.9 | Overweight |
| ≥ 30 | Obese |

### Step 3: Add the @tool Decorator

Add the decorator and write a clear docstring that describes:
- What the function does
- What parameters it accepts
- What it returns

### Step 4: Test the Tool

Call the tool with sample values and verify the output.

---

## Sample Output

```
BMI: 22.86
Category: Normal
```

---

## Requirements Checklist

- [ ] Function uses `@tool` decorator
- [ ] Function accepts height and weight parameters
- [ ] Function has type hints
- [ ] Function has a complete docstring
- [ ] BMI calculation is correct
- [ ] BMI category is determined correctly
- [ ] Returns formatted string

---

## Final Submission

Verify the tool runs without errors and produces correct output.

No GitHub submission for this milestone.
