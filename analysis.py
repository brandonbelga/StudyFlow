import pandas as pd

def analyze(data):
    print("\n--- ANALYSIS ---")

    print("Avg study time:", data["study_time"].mean())
    print("Avg phone usage:", data["phone_usage"].mean())
    print("Avg sleep:", data["sleep_hours"].mean())

    correlation = data["study_time"].corr(data["phone_usage"])
    print("Study vs Phone correlation:", correlation)

import matplotlib.pyplot as plt

def plot_dashboard(data):
    plt.figure()

    plt.plot(data["study_time"], label="Study Time")
    plt.plot(data["phone_usage"], label="Phone Usage")

    plt.title("Study vs Phone Usage Over Time")
    plt.legend()
    plt.show()

    