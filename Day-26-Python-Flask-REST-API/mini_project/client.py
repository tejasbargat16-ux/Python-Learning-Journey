import os
import requests

BASE = "http://127.0.0.1:5000/api/tasks"
HEADERS = {"X-API-Key": os.environ.get("API_KEY", "")}


def show(label, response):
    print(f"{label}: {response.status_code} {response.text.strip()}".rstrip())


def main():
    show("Create (no key)", requests.post(BASE, json={"title": "x"}, timeout=5))

    response = requests.post(
        BASE, json={"title": "Study GATE Signals"}, headers=HEADERS, timeout=5
    )
    show("Create", response)
    if response.status_code != 201:
        print("Create fail hua. API_KEY dono terminals mein same set hai?")
        return
    task_id = response.json()["id"]

    show("List", requests.get(BASE, timeout=5))
    show("Mark done", requests.put(
        f"{BASE}/{task_id}", json={"done": True}, headers=HEADERS, timeout=5))
    show("Filter done=true", requests.get(BASE, params={"done": "true"}, timeout=5))
    show("Delete", requests.delete(f"{BASE}/{task_id}", headers=HEADERS, timeout=5))
    show("Get deleted", requests.get(f"{BASE}/{task_id}", timeout=5))


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("Server nahi mila. Pehle dusre terminal mein 'python app.py' chalao.")
    except requests.exceptions.Timeout:
        print("Server ne time pe jawab nahi diya.")