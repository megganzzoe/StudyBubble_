import requests

url = "http://127.0.0.1:5000//generate_schedule"

data = {
    "tasks": [
        {"subject": "Math", "task": "Assignment 1", "deadline": "2025-10-08"},
        {"subject": "AI", "task": "Quiz Prep", "deadline": "2025-10-07"},
        {"subject": "CS", "task": "Project Work", "deadline": "2025-10-10"}
    ],
    "study_hours_per_day": 5,
    "start_time": "09:00"
}

response = requests.post(url, json=data)
print(response.json())
