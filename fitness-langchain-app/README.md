# 💪 AI-Powered Fitness Planner

A LangChain application that generates personalized fitness and diet plans using Google Gemini AI.

## 🎯 Features

- **Health Metrics Calculation**: Calculates BMI, BMR, and Maintenance Calories using a single agent
- **Weight Goal Adjustment**: Adjusts calories based on weight goal (lose/gain/maintain weight)
- **Personalized Plans**: Creates structured 7-day workout and diet plans with headings and bullet points
- **Streamlit Interface**: User-friendly web interface
- **Markdown Rendering**: Displays plans with proper formatting

## 🔄 Application Flow

```
User Input (Height, Weight, Age, Gender, Activity Level, Weight Goal, Fitness Goal)
    ↓
LangChain Agent → Health Metrics Tool (BMI, BMR, Maintenance Calories)
    ↓
RunnableParallel
    ├─→ LLM → Structured 7-Day Workout Plan
    └─→ LLM → Structured 7-Day Diet Plan
```

## 🛠️ Tech Stack

- **LangChain**: Framework for LLM applications (v1.0+)
- **Google Gemini AI**: LLM provider (gemini-2.5-flash)
- **Streamlit**: Web interface
- **Python**: Core language

## 📦 Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your API key:
   - Create a `.env` file in the project root
   - Add your Google Gemini API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

## 🚀 Running the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📝 Usage

1. **Enter your information:**
   - Height: In meters (e.g., 1.75 for 175 cm)
   - Weight: In kilograms (e.g., 70)
   - Age: In years (e.g., 30)
   - Gender: Male or Female
   - Weight Goal: Lose Weight, Gain Weight, or Maintain Weight
   - Activity Level: Select from dropdown (includes descriptions)
   - Fitness Goal: Describe your goal (e.g., "build muscle", "lose weight")

2. **Click "Generate My Fitness Plan"**

3. **View your results:**
   - Health Metrics (BMI, BMR, Maintenance Calories)
   - 7-day workout plan (structured with headings and bullet points)
   - 7-day diet plan (structured with headings and bullet points)

## 📁 Project Structure

```
fitness-langchain-app/
├── app.py                 # Streamlit UI
├── chains.py              # LangChain chains and agent logic
├── tools.py               # Health metrics calculation tool
├── requirements.txt       # Dependencies
├── .env                   # API key (create this file)
├── README.md
├── DEPLOYMENT.md
├── CODING_GUIDELINES.md
└── fitness_demo.ipynb    # Google Colab demo
```

## 🎓 Key Components

### 1. Health Metrics Tool (`tools.py`)
```python
@tool
def calculate_health_metrics(height_meters, weight_kg, age_years, gender, activity_level, weight_goal) -> str:
    # Calculates BMI, BMR, and Maintenance Calories (adjusted for weight goal)
```

### 2. Chains (`chains.py`)
- **Health Agent**: LangChain agent with health metrics tool
- **Parallel Chains**: Creates workout and diet plans simultaneously

### 3. Streamlit Interface (`app.py`)
- Input fields for all user information
- Display sections for health metrics and plans
- Download option for complete plan

## 🔑 Getting Google Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy and add to `.env` file

## 📝 Example Usage

1. Height: `1.75` (meters)
2. Weight: `70` (kg)
3. Age: `30` (years)
4. Gender: `Male`
5. Weight Goal: `Lose Weight`
6. Activity Level: `Moderately Active`
7. Fitness Goal: `build muscle and lose weight`
8. Click "Generate My Fitness Plan"
9. View personalized health metrics and 7-day plans

## 🎯 Health Metrics Explained

- **BMI (Body Mass Index)**: Weight-to-height ratio with category classification
- **BMR (Basal Metabolic Rate)**: Calories burned at rest per day
- **Maintenance Calories**: Daily calories needed based on BMR and activity level, adjusted for weight goal

## ⚠️ Important Notes

- **LangChain Version**: Requires LangChain 1.0+ for `create_agent`
- **API Key**: Must be in `.env` file (local) or Streamlit Cloud secrets (deployment)
- **Model**: Using Gemini 2.5 Flash (free tier available)

## 🤝 Contributing

This is a learning project demonstrating LangChain capabilities. Feel free to fork and modify!

## 📄 License

MIT License - feel free to use for learning purposes.

## 🙏 Acknowledgments

- Built with LangChain and Google Gemini AI
- Inspired by the need for personalized fitness guidance
