from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from langchain.agents import create_agent
from tools import calculate_health_metrics


def process_fitness_plan(
    height, weight, age, gender, activity_level, weight_goal, goal, api_key
):
    """
    Simplified fitness plan generation pipeline

    Flow:
    1. Use single agent to calculate BMI, BMR, and maintenance calories (adjusted for weight goal)
    2. Generate personalized workout and diet plans using health metrics
    """
    # Initialize LLM
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=api_key)

    # Step 1: Calculate all health metrics using single agent
    health_agent = create_agent(
        llm,
        tools=[calculate_health_metrics],
        system_prompt="You are a helpful assistant. Use tools only when it's required, in other cases give the response by your pre-trained data.",
    )

    agent_input = {
        "messages": [
            {
                "role": "user",
                "content": f"Calculate health metrics for a {gender} with height {height} meters, weight {weight} kg, age {age} years, activity level {activity_level}, and weight goal {weight_goal}. Present the results in a clear, formatted message highlighting BMI, BMR, and Maintenance Calories.",
            }
        ]
    }

    health_result_obj = health_agent.invoke(agent_input)

    # Extract health metrics - handle both string and complex object formats
    last_message = health_result_obj["messages"][-1]
    content = last_message.content

    # If content is a list (complex format), extract text
    if isinstance(content, list):
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                health_metrics = item.get("text", str(content))
                break
        else:
            health_metrics = str(content)
    elif isinstance(content, dict) and "text" in content:
        health_metrics = content.get("text", str(content))
    else:
        health_metrics = str(content)

    # Step 2: Generate personalized workout and diet plans in parallel
    workout_prompt = ChatPromptTemplate.from_template("""
Create a structured 7-day exercise plan with clear headings and bullet points.

Health Metrics: {health_metrics}
Weight Goal: {weight_goal}
Activity Level: {activity_level}
Fitness Goal: {goal}

Format:
- Use headings: "Day 1", "Day 2", etc.
- Use sub-headings for exercise types (e.g., "Cardio", "Strength", "Rest")
- Use bullet points for exercises
- Include sets/reps where applicable
- Keep it concise - no long paragraphs
- Make it personalized based on health metrics and weight goal
""")

    diet_prompt = ChatPromptTemplate.from_template("""
Create a structured 7-day diet plan with clear headings and bullet points.

Health Metrics: {health_metrics}
Weight Goal: {weight_goal}
Activity Level: {activity_level}
Fitness Goal: {goal}

Format:
- Use headings: "Day 1", "Day 2", etc.
- Use sub-headings for meals: "Breakfast", "Lunch", "Dinner", "Snacks"
- Use bullet points for food items
- Include calorie count for each meal/day
- Keep it concise - no long paragraphs
- Make it personalized based on health metrics and maintenance calories to achieve weight goal
""")

    workout_chain = workout_prompt | llm | StrOutputParser()
    diet_chain = diet_prompt | llm | StrOutputParser()

    plans = RunnableParallel(
        {"workout_plan": workout_chain, "diet_plan": diet_chain}
    )

    result = plans.invoke(
        {
            "health_metrics": health_metrics,
            "weight_goal": weight_goal,
            "activity_level": activity_level,
            "goal": goal,
        }
    )

    return {
        "health_metrics": health_metrics,
        "workout_plan": result["workout_plan"],
        "diet_plan": result["diet_plan"],
    }
