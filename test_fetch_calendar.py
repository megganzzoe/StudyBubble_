import requests
url = "http://127.0.0.1:5000/fetch_calendar_tasks?username=zoe"
r = requests.get(url)
print(r.status_code)
print(r.text)
