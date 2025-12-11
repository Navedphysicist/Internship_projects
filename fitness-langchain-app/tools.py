from langchain_core.tools import tool


@tool
def calculate_health_metrics(height_meters: float, weight_kg: float, age_years: int, gender: str, activity_level: str, weight_goal: str) -> str:
    """Calculate BMI, BMR, and Maintenance Calories all at once.

    Args:
        height_meters: Height in meters
        weight_kg: Weight in kilograms
        age_years: Age in years
        gender: "male" or "female"
        activity_level: Activity level (sedentary, lightly_active, moderately_active, very_active, extra_active)
        weight_goal: "lose_weight" or "gain_weight"

    Returns:
        String with BMI, BMR, and Maintenance Calories information
    """
    # Calculate BMI
    bmi = weight_kg / (height_meters ** 2)
    bmi_rounded = round(bmi, 2)

    if bmi < 18.5:
        bmi_category = "Underweight"
    elif bmi < 25:
        bmi_category = "Normal"
    elif bmi < 30:
        bmi_category = "Overweight"
    else:
        bmi_category = "Obese"

    # Calculate BMR (convert height to cm)
    height_cm = height_meters * 100
    base_bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age_years)

    if gender.lower() == "male":
        bmr = base_bmr + 5
    else:  # female
        bmr = base_bmr - 161

    bmr_rounded = round(bmr)

    # Calculate Maintenance Calories
    activity_factors = {
        "sedentary": 1.2,
        "lightly_active": 1.375,
        "moderately_active": 1.55,
        "very_active": 1.725,
        "extra_active": 1.9
    }

    factor = activity_factors.get(activity_level.lower(), 1.2)
    base_maintenance_calories = round(bmr * factor)

    # Adjust calories based on weight goal
    if weight_goal.lower() == "lose_weight":
        target_calories = base_maintenance_calories - \
            500  # Reduce by 500 cal for weight loss
        goal_text = "to lose weight"
    elif weight_goal.lower() == "gain_weight":
        target_calories = base_maintenance_calories + \
            500  # Increase by 500 cal for weight gain
        goal_text = "to gain weight"
    else:
        target_calories = base_maintenance_calories
        goal_text = "to maintain weight"

    return f"BMI: {bmi_rounded}, Category: {bmi_category}\nBMR: {bmr_rounded} calories per day\nMaintenance Calories {goal_text}: {target_calories} calories per day"
