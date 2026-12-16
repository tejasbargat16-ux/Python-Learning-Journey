import functools
import time
import requests


def retry(times=3, delay=1, exceptions=(requests.exceptions.Timeout,
                                        requests.exceptions.ConnectionError)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"Attempt {attempt} failed: {e.__class__.__name__}")
                    if attempt == times:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


@retry(times=3, delay=1)
def get_post(post_id):
    response = requests.get(
        f"https://jsonplaceholder.typicode.com/posts/{post_id}", timeout=5
    )
    response.raise_for_status()
    return response.json()


print(get_post(1)["id"])

try:
    get_post(99999)
except requests.exceptions.HTTPError:
    print("404 pe retry nahi hota, turant error aaya")