import requests

url = "https://jsonplaceholder.typicode.com/posts"
payload = {
    "title": "My Day 25 Post",
    "body": "Created using the requests library",
    "userId": 1,
}

try:
    response = requests.post(url, json=payload, timeout=10)
    if response.status_code == 201:
        print("Post created successfully!")
        print("New post ID:", response.json()["id"])
    else:
        print("Unexpected status:", response.status_code)
except requests.exceptions.RequestException as e:
    print("Request failed:", e)