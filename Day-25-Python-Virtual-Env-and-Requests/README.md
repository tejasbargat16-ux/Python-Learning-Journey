# Day 25: Python Virtual Environments, pip and HTTP Requests

## Overview
Virtual environments keep each project's dependencies isolated. The `requests` library lets Python programs talk to web APIs, fetch JSON data and send data to servers.

## Learning Objectives
- Create and use virtual environments with `venv`
- Manage dependencies with `pip` and `requirements.txt`
- Send GET and POST requests and read JSON responses
- Use query parameters, headers and sessions
- Handle timeouts, HTTP errors and connection errors
- Keep API keys safe using environment variables

## Concepts Covered
- `venv`, `pip install`, `pip freeze`
- HTTP methods and status codes
- `requests.get`, `requests.post`, `response.json()`
- `timeout`, `raise_for_status()`, `requests.exceptions`
- `requests.Session`
- `os.environ`

## Folder Structure
- `assets/` — Mini project execution screenshot
- `programs/` — 6 concept demos
- `practice/` — 5 exercises
- `mini_project/` — GitHub User Explorer CLI
- `venv/` — Local virtual environment (ignored in version control)

```text
Day-25-Python-Virtual-Env-and-Requests/
├── assets/
│   └── mini-project-output.png
├── mini_project/
│   ├── github_cli.log
│   └── main.py
├── practice/
│   ├── 01_post_viewer.py
│   ├── 02_todo_stats.py
│   ├── 03_weather_cli.py
│   ├── 04_create_post.py
│   └── 05_save_users.py
├── programs/
│   ├── 01_get_request.py
│   ├── 02_query_params.py
│   ├── 03_post_request.py
│   ├── 04_error_handling.py
│   ├── 05_session_and_env_key.py
│   └── 06_retry_with_requests.py
├── venv/                                # Local virtual environment
├── README.md
└── requirements.txt
```

## Programs
| File | Description |
|---|---|
| 00_venv_setup.txt | Virtual environment commands |
| 01_get_request.py | Basic GET request |
| 02_query_params.py | Query parameters |
| 03_post_request.py | POST with JSON |
| 04_error_handling.py | Timeouts and HTTP errors |
| 05_session_and_env_key.py | Session and environment variables |
| 06_retry_with_requests.py | Retry decorator with requests |

## Practice Exercises
1. Post viewer
2. Todo statistics
3. Weather CLI
4. Create post
5. Save users to JSON

## Mini Project
**GitHub User Explorer CLI**: shows a GitHub user's profile and top repositories with error handling and logging.

### Sample Output & Image Analysis
![GitHub User Explorer CLI Output](assets/mini-project-output.png)

- **Command Executed**: `python main.py tejasbargat16-ux` (inside `mini_project/`)
- **Profile Summary Displayed**:
  - Name & Handle: `Tejas Bargat (@tejasbargat16-ux)`
  - Bio, Followers (`5`), Following (`19`), and Public Repos (`24`)
- **Top 5 Repositories by Stars**:
  1. `Nexus-AIOS` (⭐ 1, `[Python]`)
  2. `nexuschat` (⭐ 1, `[Python]`)
  3. `tejasbargat16-ux` (⭐ 1, `[JavaScript]`)
  4. `Arduino-Traffic-Light` (⭐ 0, `[C++]`)
  5. `C-Programming-Learning-journey` (⭐ 0, `[C]`)
- **Architecture Shown in `main.py`**:
  - Custom exceptions (`UserNotFoundError`, `RateLimitError`)
  - `@retry` decorator handling `Timeout` and `ConnectionError`
  - `Repo` `@dataclass`, `requests.Session`, `argparse` CLI (`--top`, `-v`/`--verbose`), and persistent logging to `github_cli.log`

## How to Run
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python programs/01_get_request.py
python mini_project/main.py tejasbargat16-ux
```

## Skills Gained
API consumption, dependency management, robust network error handling, secure key handling.

## Author
Tejas — ECE student | Python Learning Journey