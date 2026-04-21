import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- CONFIG ----------------
st.set_page_config(page_title="StudyFlow", layout="wide")

# ---------------- LOAD DATA ----------------
data = pd.read_csv("study_data.csv")

# ---------------- HEADER ----------------
st.title("📊 StudyFlow Analytics Dashboard")
st.caption("Track your productivity, focus, and study efficiency over time.")

# ---------------- KPI CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Avg Study Time", f"{data['study_time'].mean():.1f} min")

with col2:
    st.metric("Avg Phone Usage", f"{data['phone_usage'].mean():.1f} min")

with col3:
    st.metric("Avg Sleep", f"{data['sleep_hours'].mean():.1f} hrs")

# ---------------- CHART SECTION ----------------
st.markdown("## 📈 Performance Trends")

fig, ax = plt.subplots()
ax.plot(data["study_time"], label="Study Time")
ax.plot(data["phone_usage"], label="Phone Usage")
ax.set_ylabel("Minutes")
ax.legend()

st.pyplot(fig)

# ---------------- INSIGHTS ----------------
st.markdown("## 🧠 Insights")

avg_phone = data["phone_usage"].mean()
avg_study = data["study_time"].mean()

if avg_phone > 4:
    st.warning("High phone usage detected — consider reducing distractions.")

if avg_study > 100:
    st.success("Strong study consistency detected.")
else:
    st.info("Increase study time for better consistency.")

# ---------------- DATA TABLE ----------------
st.markdown("## 📋 Raw Data")
st.dataframe(data)