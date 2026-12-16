import requests

url = "https://jsonplaceholder.typicode.com/todos"

try:
    response = requests.get(url, params={"userId": 1}, timeout=10)
    response.raise_for_status()
    todos = response.json()
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
else:
    total = len(todos)
    completed = sum(1 for t in todos if t["completed"])
    pending = total - completed

    print(f"Total todos : {total}")
    print(f"Completed   : {completed} ({completed / total * 100:.1f}%)")
    print(f"Pending     : {pending} ({pending / total * 100:.1f}%)")