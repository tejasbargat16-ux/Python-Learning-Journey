import os
import requests

token = os.environ.get("GITHUB_TOKEN")   # optional

headers = {"Accept": "application/vnd.github+json"}
if token:
    headers["Authorization"] = f"Bearer {token}"

with requests.Session() as session:
    session.headers.update(headers)

    response = session.get("https://api.github.com/users/octocat", timeout=10)
    response.raise_for_status()
    user = response.json()

    print("Login:", user["login"])
    print("Public repos:", user["public_repos"])
    print("Rate limit left:", response.headers.get("X-RateLimit-Remaining"))