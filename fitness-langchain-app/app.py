# ============================================================================
# IMPORTS AND SETUP
# ============================================================================
# This section imports all necessary libraries and loads environment variables
import streamlit as st
import os
import markdown
from dotenv import load_dotenv
from chains import process_fitness_plan

# Load environment variables from .env file
load_dotenv()


# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
# Configure the Streamlit page title and layout
st.set_page_config(page_title="Fitness AI Assistant", layout="wide")


# ============================================================================
# CSS STYLING SECTION
# ============================================================================
# This section defines custom CSS styles for better visual appearance
# These styles create colored boxes and borders for different sections
st.markdown("""
<style>
.plan-box {
    border: 2px solid #4CAF50;
    border-radius: 8px;
    padding: 15px;
    margin: 10px 0;
    height: 400px;
    overflow-y: auto;
    background-color: rgba(76, 175, 80, 0.05);
}
.diet-box {
    border-color: #FF6B6B;
    background-color: rgba(255, 107, 107, 0.05);
}
.health-metrics-box {
    background-color: rgba(33, 150, 243, 0.1);
    border-left: 4px solid #2196F3;
    padding: 15px;
    border-radius: 5px;
    margin: 10px 0;
}
.health-metrics-box h4 {
    margin-top: 0;
    color: #1976D2;
}
</style>
""", unsafe_allow_html=True)


# ============================================================================
# PAGE HEADER SECTION
# ============================================================================
# Display the main title and description of the application
st.title("AI-Powered Fitness Planner")
st.markdown("Generate personalized fitness and diet plans based on your health metrics using LangChain and Google Gemini AI.")


# ============================================================================
# API KEY VALIDATION SECTION
# ============================================================================
# Check if the Google API key is available in environment variables
# If not found, display an error and stop the application
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error(
        "GOOGLE_API_KEY not found. Please add your API key in Streamlit Cloud secrets.")
    st.stop()


# ============================================================================
# UI COMPONENTS - INPUT FIELDS SECTION
# ============================================================================
# This section creates all the input fields for user information
# Users can enter their health metrics and fitness goals here

st.header("Your Information")

# First row of inputs: Height, Weight, Age
col1, col2, col3 = st.columns(3)
with col1:
    height = st.number_input(
        "Height (meters)", min_value=0.5, max_value=3.0, value=1.75, step=0.01)
with col2:
    weight = st.number_input(
        "Weight (kg)", min_value=20.0, max_value=300.0, value=70.0, step=0.1)
with col3:
    age = st.number_input("Age (years)", min_value=10,
                          max_value=120, value=30, step=1)

# Second row of inputs: Gender, Weight Goal, Activity Level
col4, col5, col6 = st.columns(3)
with col4:
    gender = st.selectbox("Gender", options=["Male", "Female"])
with col5:
    weight_goal = st.selectbox("Weight Goal", options=[
                               "Lose Weight", "Gain Weight", "Maintain Weight"])
with col6:
    activity_level = st.selectbox(
        "Activity Level",
        options=[
            "Sedentary (Little or no exercise)",
            "Lightly Active (Light exercise 2-3 days/week)",
            "Moderately Active (Moderate exercise 3-5 days/week)",
            "Very Active (Hard exercise 6-7 days/week)",
            "Extra Active (Very hard exercise, physical job)"
        ]
    )

# Text input for custom fitness goal
goal = st.text_input(
    "Fitness Goal", placeholder=f"e.g., {weight_goal.lower()}, build muscle, get fit")


# ============================================================================
# MAIN LOGIC - PROCESSING SECTION
# ============================================================================
# This section handles the main application logic:
# 1. Validates user input
# 2. Calls the AI processing function
# 3. Handles errors

if st.button("Generate My Fitness Plan", type="primary"):
    # Validate that user entered a fitness goal
    if not goal or not goal.strip():
        st.error("Please enter your fitness goal!")
    else:
        try:
            # Show loading spinner while processing
            with st.spinner("Generating your personalized fitness plan..."):
                # MAIN PROCESSING: Call the function that generates the fitness plan
                # This function uses LangChain and Google Gemini AI to create personalized plans
                result = process_fitness_plan(
                    height=str(height),
                    weight=str(weight),
                    age=str(age),
                    gender=gender.lower(),
                    activity_level=activity_level.split(
                        "(")[0].strip().lower().replace(" ", "_"),
                    weight_goal=weight_goal.lower().replace(" ", "_"),
                    goal=goal,
                    api_key=api_key
                )

            # Display success message
            st.success("Your personalized fitness plan is ready!")


# ============================================================================
# DISPLAY SECTION - RESULTS RENDERING
# ============================================================================
# This section displays the generated results in a user-friendly format
# It converts markdown to HTML and applies custom styling

            # Display Health Metrics Section
            st.header("Health Metrics")
            health_metrics_text = result["health_metrics"]
            st.markdown(f"""
            <div class="health-metrics-box">
                <h4>Your Health Analysis</h4>
                <div>{health_metrics_text}</div>
            </div>
            """, unsafe_allow_html=True)

            # Display Workout and Diet Plans Side by Side
            st.header("Your 7-Day Plans")
            col1, col2 = st.columns(2)

            # Left column: Workout Plan
            with col1:
                # Convert markdown to HTML for better display
                workout_html_content = markdown.markdown(
                    result["workout_plan"])
                st.markdown(f"""
                <div class="plan-box">
                    <h3>Workout Plan</h3>
                    <div>{workout_html_content}</div>
                </div>
                """, unsafe_allow_html=True)

            # Right column: Diet Plan
            with col2:
                # Convert markdown to HTML for better display
                diet_html_content = markdown.markdown(result["diet_plan"])
                st.markdown(f"""
                <div class="plan-box diet-box">
                    <h3>Diet Plan</h3>
                    <div>{diet_html_content}</div>
                </div>
                """, unsafe_allow_html=True)


# ============================================================================
# DOWNLOAD SECTION
# ============================================================================
# This section allows users to download their complete fitness plan as a text file

            st.header("Download Your Plans")
            # Combine all plan sections into a single text format
            full_plan = f"""
PERSONALIZED FITNESS PLAN
========================

HEALTH METRICS
-------------
{result['health_metrics']}

7-DAY WORKOUT PLAN
-----------------
{result['workout_plan']}

7-DAY DIET PLAN
--------------
{result['diet_plan']}
"""
            # Create download button
            st.download_button(
                label="Download Complete Plan",
                data=full_plan,
                file_name="my_fitness_plan.txt",
                mime="text/plain",
                use_container_width=True
            )

        # Error handling: Display any errors that occur during processing
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
