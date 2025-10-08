import requests

url = "http://127.0.0.1:5000/stress_check"
data = {
    "username": "zoe",
    "answers": [3,2,4,3,2]
}

r = requests.post(url, json=data)
print(r.status_code)
print(r.json())
