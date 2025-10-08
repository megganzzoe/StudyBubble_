# stress_check.py

def stress_questionnaire():
    # List of questions
    questions = [
        "I feel overwhelmed with my workload.",
        "I have trouble focusing on my studies.",
        "I feel tired or low-energy most of the time.",
        "I’ve been skipping meals or sleep lately.",
        "I’m worried about missing deadlines."
    ]
    return {"questions": questions}

def calculate_stress(answers):
    if not answers or len(answers) == 0:
        return {"score": 0, "status": "No answers provided"}

    total_score = sum(answers)
    average = total_score / len(answers)

    if average <= 2:
        status = "Low stress — keep it up! 🌻"
    elif average <= 3.5:
        status = "Moderate stress — take a short break 😌"
    else:
        status = "High stress — relax and recharge ⚠️"

    return {"score": round(average, 2), "status": status}
