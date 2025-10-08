import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_home():
    r = requests.get(f"{BASE_URL}/")
    print("Home:", r.status_code, r.text)

def test_add_task():
    data = {"username": "zoe", "task": "Finish Math Assignment", "deadline": "2025-10-08 18:00"}
    r = requests.post(f"{BASE_URL}/add_task", json=data)
    print("Add Task:", r.status_code, r.json())

def test_complete_task():
    data = {"username": "zoe", "task": "Finish Math Assignment"}
    r = requests.post(f"{BASE_URL}/complete_task", json=data)
    print("Complete Task:", r.status_code, r.json())

def test_reminders():
    r = requests.get(f"{BASE_URL}/reminders")
    print("Reminders:", r.status_code, r.json())

def test_stress_get():
    r = requests.get(f"{BASE_URL}/stress_check")
    print("Stress GET:", r.status_code, r.json())

def test_stress_post():
    data = {"username": "zoe", "answers": [4,3,5,4,3]}
    r = requests.post(f"{BASE_URL}/stress_check", json=data)
    print("Stress POST:", r.status_code, r.json())

def test_fetch_calendar():
    r = requests.get(f"{BASE_URL}/fetch_calendar_tasks")
    print("Calendar Tasks:", r.status_code, r.json())

def test_generate_schedule():
    r = requests.get(f"{BASE_URL}/generate_schedule")
    print("Schedule:", r.status_code, r.json())

if __name__ == "__main__":
    test_home()
    test_add_task()
    test_complete_task()
    test_reminders()
    test_stress_get()
    test_stress_post()
    test_fetch_calendar()
    test_generate_schedule()
