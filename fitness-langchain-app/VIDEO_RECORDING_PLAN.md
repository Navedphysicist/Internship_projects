# Video Recording Plan: AI-Powered Fitness Planner

## Overview
This document outlines the complete video lecture series for teaching the AI-Powered Fitness Planner application. The series progresses from basic demonstration through Google Colab implementation to a complete Streamlit deployment.

---

## Part 1: Introduction (1 Video)

### Video 1: Introduction to AI-Powered Fitness Planner
**Duration:** 5-10 minutes

**Content Outline:**
- Introduction to the application
- Live demonstration of the complete application
- Show what the app does:
  - Takes user input (height, weight, age, gender, activity level, weight goal)
  - Calculates health metrics (BMI, BMR, Maintenance Calories)
  - Generates personalized 7-day workout plan
  - Generates personalized 7-day diet plan
  - Displays results in a user-friendly format
- Explain the technology stack:
  - LangChain framework
  - Google Gemini AI
  - Streamlit for UI
- Overview of what students will learn in the series

**Key Points:**
- What problem this application solves
- Features and capabilities
- End-to-end user flow demonstration
- Learning objectives for the course

---

## Part 2: Google Colab Implementation (3 Videos)

### Video 2: Setup - Installing Packages & Getting API Key
**Duration:** 10-15 minutes

**Content Outline:**
- Introduction to Google Colab
- Step 1: Installing required packages
  - `langchain`
  - `langchain-google-genai`
  - `langchain-core`
  - Show pip install command
- Step 2: Setting up Google Colab userdata
  - How to access userdata in Colab
  - How to store API key securely
  - Getting API key: `from google.colab import userdata`
  - Retrieving key: `api_key = userdata.get('GEMINI_API_KEY')`
- Best practices for API key management
- Verifying setup

**Files/Code Covered:**
- Installation commands
- API key retrieval code

**Key Points:**
- Why we use Google Colab userdata instead of hardcoding
- Security best practices
- Setting up the development environment

---

### Video 3: Defining Health Metrics Tool
**Duration:** 15-20 minutes

**Content Outline:**
- Introduction to LangChain tools
- Understanding what we need to calculate:
  - BMI (Body Mass Index)
  - BMR (Basal Metabolic Rate)
  - Maintenance Calories
- Step-by-step implementation:
  - Import: `from langchain_core.tools import tool`
  - Creating the `@tool` decorator
  - Function definition: `calculate_health_metrics`
  - Parameters explanation:
    - height_meters, weight_kg, age_years
    - gender, activity_level, weight_goal
  - BMI calculation logic
  - BMR calculation (Mifflin-St Jeor equation)
  - Activity factor application
  - Weight goal adjustment (lose/gain/maintain)
  - Return formatted string
- Testing the tool with sample inputs
- Explaining the calculations

**Files/Code Covered:**
- Complete `calculate_health_metrics` function
- Tool decorator usage
- Calculation formulas

**Key Points:**
- Understanding BMI categories
- BMR calculation for males vs females
- Activity level multipliers
- Calorie adjustments for weight goals

---

### Video 4: Creating Agent & Generating Plans
**Duration:** 20-25 minutes

**Content Outline:**
- Part 1: Collecting User Input (5 minutes)
  - Getting user information:
    - height, weight, age
    - gender, activity_level, weight_goal
    - fitness goal
  - Input validation and formatting

- Part 2: Initializing LLM (5 minutes)
  - Import: `from langchain_google_genai import ChatGoogleGenerativeAI`
  - Creating LLM instance
  - Model selection: `gemini-2.5-flash`
  - Passing API key

- Part 3: Creating Health Metrics Agent (10 minutes)
  - Import: `from langchain.agents import create_agent`
  - Understanding agents and tools
  - Creating agent with tool
  - System prompt explanation
  - Invoking agent with user input
  - Extracting health metrics from response

- Part 4: Generating Workout and Diet Plans (10 minutes)
  - Import required modules:
    - `ChatPromptTemplate`
    - `StrOutputParser`
    - `RunnableParallel`
  - Creating workout prompt template
  - Creating diet prompt template
  - Building chains:
    - `workout_chain = workout_prompt | llm | StrOutputParser()`
    - `diet_chain = diet_prompt | llm | StrOutputParser()`
  - Parallel execution with `RunnableParallel`
  - Invoking parallel chains
  - Understanding parallel processing benefits

- Part 5: Displaying Results (5 minutes)
  - Formatting and displaying health metrics
  - Displaying workout plan
  - Displaying diet plan
  - Final output presentation

**Files/Code Covered:**
- Complete Colab notebook implementation
- All imports and code sections
- Agent creation and invocation
- Parallel chain execution

**Key Points:**
- Agent pattern in LangChain
- Tool usage by agents
- Prompt engineering for structured output
- Parallel processing for efficiency
- Complete workflow from input to output

---

## Part 3: Streamlit App Implementation (6 Videos)

### Video 5: Project Setup
**Duration:** 10-15 minutes

**Content Outline:**
- Creating project folder structure
- Setting up Python virtual environment
  - Creating venv
  - Activating virtual environment
  - Why use virtual environments
- Creating `requirements.txt`
  - Listing all dependencies:
    - `streamlit`
    - `langchain`
    - `langchain-google-genai`
    - `langchain-core`
    - `python-dotenv`
    - `markdown`
  - Explaining each package
- Installing packages from requirements.txt
- Creating `.env` file for API key
- Project structure overview:
  ```
  fitness-langchain-app/
  ├── app.py
  ├── chains.py
  ├── tools.py
  ├── requirements.txt
  ├── .env
  └── README.md
  ```

**Files Created:**
- `requirements.txt`
- `.env` (template)
- Project folder structure

**Key Points:**
- Virtual environment best practices
- Dependency management
- Environment variable setup
- Project organization

---

### Video 6: Creating tools.py
**Duration:** 10-15 minutes

**Content Outline:**
- Creating `tools.py` file
- Importing required module:
  - `from langchain_core.tools import tool`
- Copying `calculate_health_metrics` function from Colab
- Explaining the function:
  - Tool decorator usage
  - Function signature and parameters
  - BMI calculation
  - BMR calculation
  - Activity factors dictionary
  - Weight goal adjustments
  - Return value formatting
- Code organization and comments
- Testing the function (optional)

**Files Created:**
- `tools.py` with complete function

**Key Points:**
- Modular code structure
- Reusability of tools
- Function documentation
- Code organization best practices

---

### Video 7: Creating chains.py
**Duration:** 20-25 minutes

**Content Outline:**
- Part 1: Imports and Setup (5 minutes)
  - Importing required modules:
    - `ChatGoogleGenerativeAI`
    - `ChatPromptTemplate`
    - `StrOutputParser`
    - `RunnableParallel`
    - `create_agent`
    - `calculate_health_metrics` from tools
  - Explaining each import

- Part 2: Main Function Structure (5 minutes)
  - Creating `process_fitness_plan` function
  - Function parameters:
    - height, weight, age, gender
    - activity_level, weight_goal, goal
    - api_key
  - Function docstring
  - Return value structure

- Part 3: LLM Initialization (3 minutes)
  - Creating LLM instance
  - Model configuration

- Part 4: Health Metrics Agent (7 minutes)
  - Creating agent with tool
  - System prompt
  - Preparing agent input
  - Invoking agent
  - Extracting health metrics with error handling:
    - Handling string format
    - Handling list format
    - Handling dict format
  - Explaining why error handling is needed

- Part 5: Parallel Plan Generation (10 minutes)
  - Creating workout prompt template
  - Creating diet prompt template
  - Building chains
  - Creating RunnableParallel
  - Invoking parallel chains
  - Returning results dictionary

**Files Created:**
- `chains.py` with complete `process_fitness_plan` function

**Key Points:**
- Function design and structure
- Agent implementation
- Error handling for different response formats
- Parallel processing
- Code organization and modularity

---

### Video 8: Creating Simple app.py Structure
**Duration:** 15-20 minutes

**Content Outline:**
- Creating `app.py` file
- Adding section comments to structure the code:
  ```python
  # ============================================================================
  # IMPORTS AND SETUP
  # ============================================================================
  
  # ============================================================================
  # PAGE CONFIGURATION
  # ============================================================================
  
  # ============================================================================
  # CSS STYLING SECTION
  # ============================================================================
  
  # ============================================================================
  # PAGE HEADER SECTION
  # ============================================================================
  
  # ============================================================================
  # API KEY VALIDATION SECTION
  # ============================================================================
  
  # ============================================================================
  # UI COMPONENTS - INPUT FIELDS SECTION
  # ============================================================================
  
  # ============================================================================
  # MAIN LOGIC - PROCESSING SECTION
  # ============================================================================
  
  # ============================================================================
  # DISPLAY SECTION - RESULTS RENDERING
  # ============================================================================
  
  # ============================================================================
  # DOWNLOAD SECTION
  # ============================================================================
  ```
- Explaining what each section will contain
- Adding placeholder comments:
  - "This section will import..."
  - "This section will handle..."
  - "Here we will add..."
- Logical flow explanation
- No actual Streamlit code yet, just structure

**Files Created:**
- `app.py` with comments and structure only

**Key Points:**
- Code organization
- Planning before implementation
- Section-based structure
- Logical flow planning

---

### Video 9: Adding Streamlit UI to app.py
**Duration:** 25-30 minutes

**Content Outline:**
- Part 1: Imports and Setup (5 minutes)
  - Adding imports:
    - `streamlit as st`
    - `os`, `markdown`
    - `dotenv`, `load_dotenv`
    - `process_fitness_plan` from chains
  - Loading environment variables

- Part 2: Page Configuration (3 minutes)
  - `st.set_page_config()`
  - Page title and layout

- Part 3: CSS Styling (5 minutes)
  - Adding custom CSS
  - Styling for plan boxes
  - Health metrics box styling
  - Explaining CSS classes

- Part 4: Page Header (2 minutes)
  - Title and description
  - User-facing information

- Part 5: API Key Validation (3 minutes)
  - Getting API key from environment
  - Error handling if key not found
  - Stopping app if no key

- Part 6: Input Fields (7 minutes)
  - Creating columns for layout
  - Height, Weight, Age inputs
  - Gender selectbox
  - Weight Goal selectbox
  - Activity Level selectbox
  - Fitness Goal text input
  - Explaining each input type

- Part 7: Main Processing Logic (5 minutes)
  - Button creation
  - Input validation
  - Calling `process_fitness_plan` function
  - Error handling with try-except
  - Loading spinner

- Part 8: Display Results (5 minutes)
  - Displaying health metrics
  - Converting markdown to HTML
  - Displaying workout plan
  - Displaying diet plan
  - Using columns for side-by-side display

- Part 9: Download Feature (3 minutes)
  - Creating download button
  - Formatting full plan text
  - File download functionality

**Files Modified:**
- `app.py` - Complete Streamlit implementation

**Key Points:**
- Streamlit components usage
- UI/UX considerations
- Error handling
- User experience flow
- Markdown to HTML conversion
- File download functionality

---

### Video 10: Final Testing & Deployment
**Duration:** 10-15 minutes

**Content Outline:**
- Running the complete application
- Testing all features:
  - Input validation
  - Health metrics calculation
  - Plan generation
  - Display formatting
  - Download functionality
- Testing with different inputs:
  - Different genders
  - Different activity levels
  - Different weight goals
- Error scenarios:
  - Missing API key
  - Invalid inputs
  - Network issues
- Code review and best practices
- Deployment options:
  - Local deployment
  - Streamlit Cloud deployment (brief mention)
- Final summary and next steps

**Key Points:**
- Testing methodology
- Error handling verification
- User experience validation
- Deployment considerations
- Course completion summary

---

## Summary

### Total Videos: 10 Videos

### Total Duration Breakdown:
- **Part 1 (Introduction):** 5-10 minutes
- **Part 2 (Colab Implementation):** 45-60 minutes
  - Video 2: 10-15 minutes
  - Video 3: 15-20 minutes
  - Video 4: 20-25 minutes
- **Part 3 (Streamlit App):** 90-120 minutes
  - Video 5: 10-15 minutes
  - Video 6: 10-15 minutes
  - Video 7: 20-25 minutes
  - Video 8: 15-20 minutes
  - Video 9: 25-30 minutes
  - Video 10: 10-15 minutes

### **Total Estimated Content: 2.5 - 3.5 hours**

### Learning Path:
1. **Introduction** → Understanding what we're building
2. **Colab Implementation** → Learning core concepts in a simple environment
3. **Streamlit App** → Building a complete production-ready application

### Skills Students Will Learn:
- LangChain framework usage
- Google Gemini AI integration
- Agent and tool creation
- Parallel processing with LangChain
- Streamlit UI development
- Project structure and organization
- Error handling and validation
- Code modularity and best practices

---

## Notes for Recording

- Each video should be self-contained but build on previous concepts
- Use clear, step-by-step explanations
- Show code typing (vibe coding) rather than copy-paste
- Explain "why" not just "what"
- Include common mistakes and how to avoid them
- Use real examples and test cases
- Keep a consistent coding style throughout
- Pause to explain complex concepts
- Encourage students to code along

---

## File Structure Reference

```
fitness-langchain-app/
├── app.py              (Video 8, 9)
├── chains.py           (Video 7)
├── tools.py            (Video 6)
├── requirements.txt    (Video 5)
├── .env                (Video 5)
├── fitness_demo.ipynb  (Videos 2, 3, 4)
└── README.md           (Optional)
```

---

*End of Video Recording Plan*

