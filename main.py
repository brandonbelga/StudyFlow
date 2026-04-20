import pandas as pd
from analysis import analyze, plot_dashboard
from report import weekly_report
from recommendations import generate_recommendation

data = pd.read_csv("data.csv")

print(data)

analyze(data)
plot_dashboard(data)
weekly_report(data)
generate_recommendation(data)