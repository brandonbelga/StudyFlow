from fpdf import FPDF
from metrics import productivity_score

def weekly_report(data):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Weekly Study Report", ln=True)

    total_study = data["study_time"].sum()
    avg_sleep = data["sleep_hours"].mean()

    pdf.cell(200, 10, txt=f"Total Study Time: {total_study}", ln=True)
    pdf.cell(200, 10, txt=f"Average Sleep: {avg_sleep:.2f}", ln=True)

    # best/worst day
    data["productivity"] = data.apply(
        lambda row: productivity_score(
            row["study_time"],
            row["phone_usage"],
            row["sleep_hours"]
        ),
        axis=1
    )

    best = data.loc[data["productivity"].idxmax(), "date"]
    worst = data.loc[data["productivity"].idxmin(), "date"]

    pdf.cell(200, 10, txt=f"Best Day: {best}", ln=True)
    pdf.cell(200, 10, txt=f"Worst Day: {worst}", ln=True)

    pdf.output("weekly_report.pdf")