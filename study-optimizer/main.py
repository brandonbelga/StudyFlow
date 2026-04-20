import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("study_data.csv")

print(data)

# --- basic insight ---
print("Average focus:", data["focus"].mean())

# --- inefficiency detection ---
low_focus = data[data["focus"] < 3]

print("\nLow focus sessions:")
print(low_focus)

# --- GRAPH 1: focus over time ---
plt.bar(data["subject"], data["focus"])
plt.title("Focus by Subject")
plt.xlabel("Subject")
plt.ylabel("Focus")
plt.show()

# Productivity score (simple model)
data["productivity"] = data["focus"] - data["distractions"]

print("\nProductivity scores:")
print(data[["subject", "productivity"]])

best_subject = data.groupby("subject")["productivity"].mean().idxmax()
print("\nMost productive subject:", best_subject)