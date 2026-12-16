from email import header
from urllib3.util import url
import requests

url = "https://jsonplaceholder.typicode.com/posts"
payload = {"title": "Python Day 25", "body": "Learning requests", "userId": 1}
headers = {"User-Agent": "Day25-Learner"}

response = requests.post(url, json=payload, headers=headers, timeout=10)

print("Status:", response.status_code)
print(response.json())