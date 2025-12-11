# Milestone 11: Create chains.py - Part 1 (Agent Setup)

## Problem Statement

Create the first part of `chains.py` - set up the LLM, create the health metrics agent, and extract health metrics from the agent response.

---

## Estimated Time

20 to 25 minutes

---

## Objectives

1. Create chains.py file with imports
2. Initialize the LLM
3. Create the health metrics agent
4. Invoke the agent and extract health metrics
5. Handle different response formats

---

## Instructions

### Step 1: Sync with Main Branch

```bash
git checkout main
git pull origin main
```

### Step 2: Create a New Branch

```bash
git checkout -b milestone-11-chains-part1
```

### Step 3: Create chains.py

Create a new file `chains.py` in the project root.

### Step 4: Add Imports

Import the necessary modules:
- LLM class from langchain_google_genai
- Agent creation function from langchain.agents
- Your tool from tools.py

### Step 5: Create the Main Function

Create a function `process_fitness_plan` that accepts:
- height, weight, age, gender
- activity_level, weight_goal, goal
- api_key

### Step 6: Initialize LLM and Create Agent

Inside the function:
1. Initialize the LLM with the API key
2. Create an agent with your health metrics tool
3. Prepare the agent input message
4. Invoke the agent

### Step 7: Handle Response Formats

The agent can return responses in different formats. Extract the text content safely.

---

## Sample Output

After invoking the agent, the health_metrics variable should contain:

```
Based on the calculations:

**BMI Analysis:**
- Your BMI is 22.86
- Category: Normal weight
- This indicates a healthy weight for your height

**BMR (Basal Metabolic Rate):**
- Your BMR is 1,680 calories per day
- This is the energy your body needs at complete rest

**Daily Calorie Target:**
- For your goal to lose weight: 2,104 calories per day
- This includes a 500 calorie deficit for gradual weight loss

These metrics will be used to create your personalized fitness and diet plans.
```

---

## Requirements Checklist

- [ ] chains.py file created
- [ ] All necessary imports added
- [ ] Tool imported from tools.py
- [ ] Function accepts all required parameters
- [ ] LLM initialized with API key
- [ ] Agent created with tool
- [ ] Agent invoked successfully
- [ ] Response format handling implemented
- [ ] Health metrics extracted correctly

---

## Hint

For handling different response formats:
```python
content = response["messages"][-1].content

# Content might be:
# - A string: use directly
# - A list: find item with type == "text"
# - A dict: get the "text" key
```

---

## Pull Request Instructions

1. Stage chains.py
2. Commit with message like "Milestone 11 - chains.py Part 1: Agent setup"
3. Push your branch
4. Create a Pull Request
5. Merge to main

---

## Final Submission

Verify chains.py with agent setup is visible on GitHub.
