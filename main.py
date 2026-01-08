import streamlit as st

st.set_page_config(page_title="Advanced BMI Calculator", page_icon="💪")

st.title("💪 Advanced BMI & Health Suggestion Calculator")
st.write("Track your health and get **personalized health suggestions** based on your BMI, age, and activity level.")

# Session state
if 'history' not in st.session_state:
    st.session_state.history = []

# Inputs
col1, col2 = st.columns(2)
with col1:
    weight = st.number_input("⚖️ Enter your weight (kg)", min_value=1.0)
with col2:
    age = st.number_input("🎂 Enter your age", min_value=1, max_value=120)

gender = st.radio("🚻 Select your gender", ("Male", "Female", "Prefer not to say"))

# Height
status = st.radio("📏 Select your height format:", ("cms", "meters", "feet"))

if status == "cms":
    height = st.number_input("Centimeters", min_value=1.0)
    height_m = height / 100
elif status == "meters":
    height = st.number_input("Meters", min_value=0.5)
    height_m = height
else:
    height = st.number_input("Feet", min_value=1.0)
    height_m = height / 3.28

activity_level = st.selectbox(
    "🏃‍♂️ Select your activity level:",
    (
        "Sedentary (little/no exercise)",
        "Lightly active (1-3 days/week)",
        "Moderately active (3-5 days/week)",
        "Very active (6-7 days/week)",
        "Super active (twice/day or physical job)",
    ),
)

if st.button("✅ Calculate BMI & Suggestions"):
    if height_m <= 0:
        st.error("⚠️ Height must be greater than zero.")
    else:
        bmi = round(weight / (height_m ** 2), 2)

        st.session_state.history.append({
            "BMI": bmi,
            "Weight": weight,
            "Height": height,
            "Unit": status,
            "Age": age,
            "Gender": gender,
            "Activity": activity_level
        })

        st.subheader(f"🔍 Your BMI is **{bmi}**")

        if bmi < 16:
            st.error("Extremely Underweight")
            suggestion = "Increase calories & consult a doctor."
        elif bmi < 18.5:
            st.warning("Underweight")
            suggestion = "Add protein & healthy carbs."
        elif bmi < 25:
            st.success("Healthy")
            suggestion = "Maintain your lifestyle."
        elif bmi < 30:
            st.warning("Overweight")
            suggestion = "Reduce fats & increase cardio."
        else:
            st.error("Extremely Overweight")
            suggestion = "Medical guidance recommended."

        st.info(f"💡 **Health Tip:** {suggestion}")

        # BMR
        if gender == "Male":
            bmr = 10 * weight + 6.25 * height_m * 100 - 5 * age + 5
        elif gender == "Female":
            bmr = 10 * weight + 6.25 * height_m * 100 - 5 * age - 161
        else:
            bmr = 10 * weight + 6.25 * height_m * 100 - 5 * age - 78

        activity_multipliers = {
            "Sedentary (little/no exercise)": 1.2,
            "Lightly active (1-3 days/week)": 1.375,
            "Moderately active (3-5 days/week)": 1.55,
            "Very active (6-7 days/week)": 1.725,
            "Super active (twice/day or physical job)": 1.9
        }

        calories = round(bmr * activity_multipliers[activity_level])

        with st.expander("📊 Calorie & Diet Recommendations"):
            st.write(f"🔥 **Daily Calories:** {calories} kcal")
            if bmi < 18.5:
                st.write("➡️ Eat +500 kcal surplus")
            elif bmi > 25:
                st.write("➡️ Eat -500 kcal deficit")
            else:
                st.write("➡️ Maintain calories")

        with st.expander("💪 Exercise Suggestions"):
            if bmi < 18.5:
                st.write("- Strength training")
            elif bmi < 25:
                st.write("- Jogging, yoga, swimming")
            else:
                st.write("- Walking, cycling, HIIT")

# History
if st.checkbox("🕒 Show Previous Calculations"):
    for i, r in enumerate(st.session_state.history[::-1], 1):
        st.write(f"{i}. BMI: {r['BMI']} | {r['Weight']}kg | {r['Height']} {r['Unit']}")

if st.button("🔄 Reset Data"):
    st.session_state.history.clear()
    st.success("All data cleared ✅")
