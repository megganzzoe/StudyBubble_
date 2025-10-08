import requests

url = "http://127.0.0.1:5000/add_task"
data = {
    "username": "zoe",
    "task": "Math Homework",
    "deadline": "2025-10-08 18:00"
}

r = requests.post(url, json=data)
print(r.status_code)
print(r.json())
