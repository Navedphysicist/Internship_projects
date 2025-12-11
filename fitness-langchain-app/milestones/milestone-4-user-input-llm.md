# Milestone 4: Collect User Input and Initialize LLM

## Problem Statement

Collect user health information through input prompts and initialize the Google Gemini LLM.

---

## Estimated Time

15 to 20 minutes

---

## Objectives

1. Create input prompts to collect user information
2. Store inputs in appropriate variable types
3. Initialize the Google Gemini LLM

---

## Instructions

### Step 1: Collect User Input

Create input prompts to collect:
- Height (in meters)
- Weight (in kg)
- Age (in years)
- Gender
- Activity level
- Weight goal
- Fitness goal (free text)

Convert inputs to appropriate types:
- Height, Weight → float
- Age → int
- Text inputs → lowercase string

### Step 2: Initialize the LLM

Import and create an instance of the Google Gemini chat model.

Pass your API key to the model.

---

## Sample Values for Testing

| Field | Sample Value |
|-------|--------------|
| Height | 1.75 |
| Weight | 70 |
| Age | 30 |
| Gender | male |
| Activity Level | moderately_active |
| Weight Goal | lose_weight |
| Fitness Goal | build muscle and get fit |

---

## Expected Output

After running:
- All user inputs collected and stored
- LLM initialized without errors

**Sample LLM test (optional):**
```python
response = llm.invoke("Hello, how are you?")
print(response.content)
```

Output: A response from the model

---

## Requirements Checklist

- [ ] All 7 inputs collected
- [ ] Height and weight are float type
- [ ] Age is int type
- [ ] Text inputs normalized to lowercase
- [ ] LLM imported correctly
- [ ] LLM initialized with API key
- [ ] No errors when running

---

## Final Submission

Verify all inputs are collected and LLM is initialized without errors.

No GitHub submission for this milestone.
