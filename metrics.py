def productivity_score(study_time, phone_usage, sleep_hours):
    return study_time * (sleep_hours / (phone_usage + 1))
    