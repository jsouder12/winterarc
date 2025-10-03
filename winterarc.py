import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

#streamlit run Winter_Arc.py

# -------------------------------
# 1. Sidebar: Arc Setup
# -------------------------------
st.sidebar.title("Winter Arc Setup")
arc_start = st.sidebar.date_input("Start Date", datetime(2025, 10, 1))
arc_end = st.sidebar.date_input("End Date", datetime(2026, 1, 1))
focus_areas = st.sidebar.multiselect("Focus Areas", ["Fitness", "Mindset", "Productivity", "Nutrition", "Sleep", "Reading"])

# -------------------------------
# 2. Daily Check-In
# -------------------------------
st.title("❄️ Winter Arc Tracker")
st.subheader("Daily Progress Log")

today = datetime.today().date()
st.write(f"**Date:** {today}")

# Example inputs (customize as needed)
completed_tasks = st.multiselect("Tasks Completed Today", ["Workout", "Eat Right", "Read 10 pages", "Sauna"])
mood = st.slider("Mood Rating", 1, 10)
energy = st.slider("Energy Level", 1, 10)

# -------------------------------
# Workout Tracker
# -------------------------------
st.subheader("🏋️‍♀️ Workout Log")

exercise = st.text_input("Exercise Name (e.g., Squat, Bench Press)")
weight_used = st.number_input("Weight Used (lbs)", min_value=0.0, step=5.0)
reps = st.number_input("Reps Completed", min_value=0, step=1)
sets = st.number_input("Sets Completed", min_value=0, step=1)

if "workouts" not in st.session_state:
    st.session_state.workouts = []

if st.button("Log Workout"):
    st.session_state.workouts.append({
        "date": today,
        "exercise": exercise,
        "weight": weight_used,
        "reps": reps,
        "sets": sets
    })
    st.success("Workout logged!")


# -------------------------------
# 3. Data Storage (Temporary)
# -------------------------------
# Replace with persistent storage later (CSV, database, etc.)
if "log" not in st.session_state:
    st.session_state.log = []

if st.button("Log Today"):
    st.session_state.log.append({
        "date": today,
        "tasks": completed_tasks,
        "mood": mood,
        "energy": energy
    })
    st.success("Logged successfully!")

# -------------------------------
# 4. Progress Visualization
# -------------------------------
st.subheader("📈 Progress Overview")

if st.session_state.log:
    df = pd.DataFrame(st.session_state.log)
    df["task_count"] = df["tasks"].apply(len)

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Mood Over Time**")
        fig_mood = px.line(df, x="date", y="mood", markers=True)
        st.plotly_chart(fig_mood, use_container_width=True)

    with col2:
        st.write("**Tasks Completed**")
        fig_tasks = px.bar(df, x="date", y="task_count", color="task_count")
        st.plotly_chart(fig_tasks, use_container_width=True)

# -------------------------------
# Weight Progress Graph
# -------------------------------
st.subheader("📈 Weight Progress by Exercise")

if st.session_state.workouts:
    workout_df = pd.DataFrame(st.session_state.workouts)

    selected_exercise = st.selectbox("Select Exercise", workout_df["exercise"].unique())

    filtered_df = workout_df[workout_df["exercise"] == selected_exercise]

    fig_weight = px.line(filtered_df, x="date", y="weight", markers=True,
                         title=f"{selected_exercise} Weight Progress")
    st.plotly_chart(fig_weight, use_container_width=True)


# -------------------------------
# 5. Summary Section
# -------------------------------
st.subheader("🧠 Weekly Summary")

if st.session_state.log:
    avg_mood = df["mood"].mean()
    avg_energy = df["energy"].mean()
    total_tasks = df["task_count"].sum()

    st.markdown(f"""
    - **Average Mood:** {avg_mood:.1f}
    - **Average Energy:** {avg_energy:.1f}
    - **Total Tasks Completed:** {total_tasks}
    """)

# -------------------------------
# 6. Arc Theme & Motivation
# -------------------------------
st.markdown("---")
st.markdown("💬 *“Winter is the season of quiet power. Every rep, every page, every breath counts.”*")
