# Milestone 5: Create Agent and Get Health Metrics

## Problem Statement

Create a LangChain agent that uses your health metrics tool to calculate BMI, BMR, and Maintenance Calories based on user input.

---

## Estimated Time

20 to 25 minutes

---

## Objectives

1. Create an agent with your health metrics tool
2. Invoke the agent with user information
3. Extract the health metrics from the response

---

## Instructions

### Step 1: Create the Agent

Create an agent using:
- Your LLM
- Your health metrics tool
- A system prompt that tells the agent to use tools when required

### Step 2: Prepare Agent Input

Create the input message asking the agent to calculate health metrics for the user.

Include all user information in the message:
- Gender, height, weight, age
- Activity level, weight goal

### Step 3: Invoke the Agent

Call the agent with your input and get the response.

### Step 4: Extract Health Metrics

Get the content from the agent's response.

---

## Sample Agent Input

```python
agent_input = {
    "messages": [{
        "role": "user",
        "content": "Calculate health metrics for a male with height 1.75 meters, weight 70 kg, age 30 years, activity level moderately_active, and weight goal lose_weight."
    }]
}
```

## Sample Output

After invoking the agent, you should see health metrics like:

```
BMI: 22.86, Category: Normal
BMR: 1680 calories per day
Maintenance Calories to lose weight: 2104 calories per day
```

---

## Hint

The agent returns a response object. The health metrics are in:
```python
health_result["messages"][-1].content
```

---

## Requirements Checklist

- [ ] Agent created with LLM and tool
- [ ] System prompt provided
- [ ] Agent input formatted correctly
- [ ] Agent invoked successfully
- [ ] Health metrics extracted from response

---

## Final Submission

Verify the agent returns calculated health metrics.

No GitHub submission for this milestone.
