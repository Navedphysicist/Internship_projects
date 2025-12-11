# Milestone 10: Create tools.py

## Problem Statement

Create a `tools.py` file containing the health metrics calculation tool from your Colab notebook.

---

## Estimated Time

15 to 20 minutes

---

## Objectives

1. Create a modular tools.py file
2. Move your health metrics tool to this file
3. Ensure it can be imported by other modules

---

## Instructions

### Step 1: Sync with Main Branch

```bash
git checkout main
git pull origin main
```

### Step 2: Create a New Branch

```bash
git checkout -b milestone-10-tools-file
```

### Step 3: Create tools.py

Create a new file `tools.py` in the project root.

Copy your `calculate_health_metrics` function from the Colab notebook.

Include:
- Import for the tool decorator
- The function with @tool decorator
- Proper docstring and type hints

### Step 4: Test the Import

Verify the module can be imported:
```python
from tools import calculate_health_metrics
```

---

## Sample Output

When the tool is called, it should return output like:

```
BMI: 22.86, Category: Normal
BMR: 1680 calories per day
Maintenance Calories to lose weight: 2104 calories per day
```

---

## Requirements Checklist

- [ ] tools.py file created
- [ ] Tool decorator imported
- [ ] Function has @tool decorator
- [ ] Function has type hints
- [ ] Function has complete docstring
- [ ] Module can be imported without errors

---

## Pull Request Instructions

1. Stage tools.py
2. Commit with a meaningful message
3. Push your branch
4. Create a Pull Request
5. Merge to main

---

## Final Submission

Verify tools.py is visible on GitHub.
