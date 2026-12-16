import requests


def fetch(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()   # 4xx/5xx pe exception
        return response.json()
    except requests.exceptions.Timeout:
        print("Timeout: server ne time pe jawab nahi diya")
    except requests.exceptions.ConnectionError:
        print("Connection error: internet ya domain check karo")
    except requests.exceptions.HTTPError as e:
        print("HTTP error:", e)
    except requests.exceptions.RequestException as e:
        print("Other request error:", e)
    return None


print(fetch("https://jsonplaceholder.typicode.com/posts/1")["id"])
print(fetch("https://jsonplaceholder.typicode.com/posts/99999"))
print(fetch("https://this-domain-does-not-exist-12345.com"))