import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def fetch_post(post_id):
    try:
        response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError:
        print(f"Post {post_id} not found.")
    except requests.exceptions.Timeout:
        print("Server ne time pe jawab nahi diya.")
    except requests.exceptions.ConnectionError:
        print("Connection error: internet check karo.")
    return None


try:
    post_id = int(input("Post ID (1-100): "))
except ValueError:
    print("Please enter a valid number.")
else:
    if not 1 <= post_id <= 100:
        print("ID 1 se 100 ke beech honi chahiye.")
    else:
        post = fetch_post(post_id)
        if post:
            print(f"\nTitle: {post['title']}")
            print(f"Body:\n{post['body']}")