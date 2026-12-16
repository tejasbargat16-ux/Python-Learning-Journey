import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)

print("Status:", response.status_code)
print("Content-Type:", response.headers["Content-Type"])

data = response.json()
print(type(data))
print("Title:", data["title"])