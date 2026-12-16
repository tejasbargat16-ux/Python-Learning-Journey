import requests

url = "https://jsonplaceholder.typicode.com/posts"
params = {"userID": 1}

response = requests.get(url, params=params, timeout=10)
print("URL:", response.url)

posts = response.json()
print("Total posts:", len(posts))

for post in posts[:3]:
    print(f"{post['id']}: {post['title'][:20]}...")