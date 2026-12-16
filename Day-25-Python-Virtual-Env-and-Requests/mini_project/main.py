import argparse
import functools
import logging
import os
import sys
import time
from dataclasses import dataclass
from datetime import datetime

import requests

BASE_URL = "https://api.github.com"
LOG_FILE = "github_cli.log"

logger = logging.getLogger("github_cli")


# ---------- Custom exceptions ----------
class UserNotFoundError(Exception):
    pass


class RateLimitError(Exception):
    pass


# ---------- Retry decorator (Day 20 + 22) ----------
def retry(times=3, delay=1,
          exceptions=(requests.exceptions.Timeout,
                      requests.exceptions.ConnectionError)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    logger.warning("Attempt %d/%d failed: %s",
                                   attempt, times, e.__class__.__name__)
                    if attempt == times:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


# ---------- Data model (Day 22) ----------
@dataclass
class Repo:
    name: str
    stars: int
    language: str | None
    description: str | None


# ---------- Logging ----------
def setup_logging(verbose: bool) -> None:
    if logger.handlers:          # dobara call ho to duplicate handlers na bane
        return
    logger.setLevel(logging.DEBUG)

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s", "%Y-%m-%d %H:%M:%S"))
    logger.addHandler(file_handler)

    if verbose:
        console = logging.StreamHandler()
        console.setLevel(logging.DEBUG)
        console.setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
        logger.addHandler(console)


# ---------- API layer ----------
def build_headers(token: str | None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Day25-GitHub-Explorer",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


@retry(times=3, delay=1)
def api_get(session: requests.Session, path: str, params: dict | None = None):
    response = session.get(f"{BASE_URL}{path}", params=params, timeout=10)
    remaining = response.headers.get("X-RateLimit-Remaining")
    logger.debug("GET %s -> %s (rate limit left: %s)",
                 path, response.status_code, remaining)

    if response.status_code == 404:
        raise UserNotFoundError(path)

    if response.status_code in (403, 429) and remaining == "0":
        reset = response.headers.get("X-RateLimit-Reset")
        when = (datetime.fromtimestamp(int(reset)).strftime("%H:%M:%S")
                if reset else "thodi der baad")
        raise RateLimitError(when)

    response.raise_for_status()
    return response.json()


def fetch_user(session: requests.Session, username: str) -> dict:
    return api_get(session, f"/users/{username}")


def fetch_top_repos(session: requests.Session, username: str, top: int) -> list[Repo]:
    data = api_get(session, f"/users/{username}/repos", params={"per_page": 100})
    repos = [
        Repo(r["name"], r["stargazers_count"], r["language"], r["description"])
        for r in data
    ]
    repos.sort(key=lambda r: r.stars, reverse=True)
    return repos[:top]


# ---------- Display ----------
def print_profile(user: dict) -> None:
    print(f"\n{user.get('name') or user['login']} (@{user['login']})")
    print(f"Bio       : {user.get('bio') or 'N/A'}")
    print(f"Followers : {user['followers']}")
    print(f"Following : {user['following']}")
    print(f"Repos     : {user['public_repos']}")


def print_repos(repos: list[Repo]) -> None:
    if not repos:
        print("\nNo public repositories.")
        return
    print(f"\nTop {len(repos)} repositories by stars:")
    for i, r in enumerate(repos, start=1):
        print(f"{i}. {r.name}  ⭐ {r.stars}  [{r.language or 'N/A'}]")
        if r.description:
            print(f"   {r.description}")


# ---------- CLI ----------
def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("--top must be 1 or more")
    return number


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="GitHub User Explorer")
    parser.add_argument("username", help="GitHub username")
    parser.add_argument("--top", type=positive_int, default=5,
                        help="Number of top repos to show (default: 5)")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="Show debug logs in terminal")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    setup_logging(args.verbose)

    token = os.environ.get("GITHUB_TOKEN")
    logger.info("Lookup started for '%s' (token: %s)",
                args.username, "yes" if token else "no")

    with requests.Session() as session:
        session.headers.update(build_headers(token))
        try:
            user = fetch_user(session, args.username)
            repos = fetch_top_repos(session, args.username, args.top)
        except UserNotFoundError:
            logger.warning("User '%s' not found", args.username)
            print(f"User '{args.username}' not found.")
            return 1
        except RateLimitError as e:
            logger.error("Rate limit reached, resets at %s", e)
            print(f"Rate limit reached. Limit reset hoga: {e}")
            print("Tip: GITHUB_TOKEN set karo, limit badh jaati hai.")
            return 1
        except requests.exceptions.Timeout:
            logger.error("Request timed out")
            print("Request timed out. Baad mein try karo.")
            return 1
        except requests.exceptions.ConnectionError:
            logger.error("Connection error")
            print("Internet connection check karo.")
            return 1
        except requests.exceptions.RequestException as e:
            logger.error("Request failed: %s", e)
            print("Request failed:", e)
            return 1

    print_profile(user)
    print_repos(repos)
    logger.info("Lookup finished for '%s' (%d repos shown)",
                args.username, len(repos))
    return 0


if __name__ == "__main__":
    sys.exit(main())