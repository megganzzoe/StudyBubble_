import requests

url = "http://127.0.0.1:5000/generate_schedule"
data = {
    "tasks": [
        {"subject": "Math", "task": "Assignment 1", "deadline": "2025-10-06"},
        {"subject": "Science", "task": "Project", "deadline": "2025-10-07"}
    ],
    "study_hours_per_day": 4,
    "start_time": "09:00"
}

response = requests.post(url, json=data)
print(response.json())
