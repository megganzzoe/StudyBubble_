import requests

url = "http://127.0.0.1:5000/stress_check"
data = {"answers": [3, 2, 1, 4]}  # example answers
response = requests.post(url, json=data)
print(response.json())
