import json
import requests
from dataclasses import dataclass, asdict

URL = "https://jsonplaceholder.typicode.com/users"


@dataclass
class User:
    name: str
    email: str
    city: str


def fetch_users() -> list[User]:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    return [
        User(name=u["name"], email=u["email"], city=u["address"]["city"])
        for u in response.json()
    ]


def save_users(users: list[User], filename: str = "users.json") -> None:
    with open(filename, "w", encoding="utf-8") as f:
        json.dump([asdict(u) for u in users], f, indent=4)


try:
    users = fetch_users()
except requests.exceptions.RequestException as e:
    print("Could not fetch users:", e)
else:
    save_users(users)
    print(f"Saved {len(users)} users to users.json")
    print(users[0])