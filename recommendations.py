def generate_recommendation(data):
    avg_phone = data["phone_usage"].mean()
    avg_study = data["study_time"].mean()

    if avg_phone > 4:
        print("Recommendation: Reduce phone usage by 30% to improve efficiency.")

    if avg_study < 100:
        print("Recommendation: Increase total study time for better consistency.")