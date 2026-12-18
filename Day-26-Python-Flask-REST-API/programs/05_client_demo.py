import requests

BASE = "http://127.0.0.1:5000/api/books"

r = requests.get(BASE, timeout=5)
print(r.status_code, len(r.json()))

r = requests.post(BASE, json={"title": "Fluent Python", "author": "Luciano Ramalho"}, timeout=5)
print(r.status_code, r.json())
new_id = r.json()["id"]

r = requests.put(f"{BASE}/{new_id}", json={"title": "Fluent Python, 2nd Ed"}, timeout=5)
print(r.status_code, r.json())

r = requests.delete(f"{BASE}/{new_id}", timeout=5)
print(r.status_code)

r = requests.get(f"{BASE}/{new_id}", timeout=5)
print(r.status_code, r.json())