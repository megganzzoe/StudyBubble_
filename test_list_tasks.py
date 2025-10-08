# test_list_tasks.py
import requests
url = "http://127.0.0.1:5000/generate_schedule?username=zoe"
r = requests.get(url)
print("status:", r.status_code)
print(r.text)
