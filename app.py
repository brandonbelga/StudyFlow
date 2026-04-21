import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("StudyFlow Dashboard")

data = pd.read_csv("study_data.csv")

st.write("### Raw Data")
st.write(data)

st.write("### Study vs Phone Usage")

fig, ax = plt.subplots()
ax.plot(data["study_time"], label="Study Time")
ax.plot(data["phone_usage"], label="Phone Usage")
ax.legend()

st.pyplot(fig)