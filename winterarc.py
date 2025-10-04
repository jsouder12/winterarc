import streamlit as st

st.title("🏔️ Winter Arc Tracker")

# Weekly gym plan
st.subheader("🗓️ Weekly Gym Setup")
gym_days = st.number_input("How many days per week do you plan to go to the gym?", min_value=1, max_value=7)

exercise_plan = {}
for i in range(1, gym_days + 1):
    day = st.text_input(f"Day {i} name (e.g., Monday)", key=f"day_{i}")
    workout = st.text_input(f"What exercises do you do on {day}?", key=f"workout_{i}")
    exercise_plan[day] = workout

# Daily log section
st.subheader("📅 Daily Log")
today_gym = st.checkbox("Went to the gym today")
ate_well = st.checkbox("Ate well today")

# Summary
st.subheader("📈 Progress Summary")
st.write("Your weekly plan:")
for day, workout in exercise_plan.items():
    st.write(f"**{day}**: {workout}")

st.write("Today's tasks:")
if today_gym:
    st.success("✅ Gym session logged")
if ate_well:
    st.success("✅ Healthy eating logged")