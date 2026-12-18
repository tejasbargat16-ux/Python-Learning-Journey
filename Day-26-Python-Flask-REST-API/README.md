# Day 26: Python Flask REST API

Building REST APIs with Flask — routes, JSON, CRUD, status codes, API-key auth,
and a `requests`-based client. Includes pytest coverage and a mini project
(a persistent Task API that recovers from corrupted JSON files).

## Project structure

```
Day-26-Python-Flask-REST-API/
├── programs/               # Concept demos
│   ├── 01_hello_flask.py       # Minimal Flask app
│   ├── 02_json_routes.py       # jsonify + GET endpoints
│   ├── 03_post_json.py         # POST + request.get_json()
│   ├── 05_client_demo.py       # requests client hitting books API
│   ├── books_api.py            # Full CRUD Books API
│   └── test_books_api.py       # pytest tests (6 tests)
├── practice/               # Exercises
│   ├── 01_status_api.py        # Status codes practice
│   ├── 02_calc_api.py          # Query params practice
│   ├── notes_api.py            # Notes CRUD exercise
│   ├── 04_students_api.py      # Students API exercise
│   └── test_notes_api.py       # Tests for notes API
└── mini_project/          # Capstone: Task Manager API
    ├── app.py                  # API with logging + API-key auth
    ├── client.py               # requests client demo
    ├── test_app.py             # pytest tests (14 tests)
    └── tasks.json              # JSON file persistence
```

## Requirements

- Python 3.10+ (uses `X | Y` type unions)
- Flask, pytest, requests:

```bash
pip install flask pytest requests
```

## How to run

### 1. Programs (Books API)

```bash
cd programs
python books_api.py          # server on http://127.0.0.1:5000
```

In a **second terminal**:

```bash
cd programs
python 05_client_demo.py     # GET/POST/PUT/DELETE against the running server
```

Run the tests:

```bash
cd programs
python -m pytest test_books_api.py -v
```

### 2. Mini project (Task Manager API)

The server needs an `API_KEY` environment variable — write endpoints
(POST/PUT/DELETE) reject requests without the matching `X-API-Key` header.

**Windows (Git Bash):**

```bash
cd mini_project
export API_KEY="secret123"
python app.py
```

**Windows (cmd):**

```cmd
cd mini_project
set API_KEY=secret123
python app.py
```

In a **second terminal**, with the *same* key:

```bash
cd mini_project
export API_KEY="secret123"
python client.py
```

Run the tests (no server needed — tests use Flask's test client):

```bash
cd mini_project
python -m pytest test_app.py -v
```

## API reference (mini project)

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| GET | `/api/tasks` | — | List tasks; filter with `?done=true\|false` |
| GET | `/api/tasks/<id>` | — | Get one task |
| POST | `/api/tasks` | X-API-Key | Create task `{"title": "..."}` |
| PUT | `/api/tasks/<id>` | X-API-Key | Update `title` and/or `done` |
| DELETE | `/api/tasks/<id>` | X-API-Key | Delete task |

## Common errors and fixes

### `ModuleNotFoundError: No module named 'flask'` (or `requests`)

```bash
pip install flask pytest requests
```

### `ConnectionError` / "Server nahi mila" when running the client

The Flask server isn't running. Start it first in another terminal:

```bash
python app.py     # or books_api.py
```

### Write endpoints return **401 Invalid or missing API key**

Your `X-API-Key` header doesn't match the server's `API_KEY`. Set the *same*
value in **both** terminals (server and client).

### Write endpoints return **500 Server API key is not configured**

The server was started without `API_KEY` set. Stop it, set the variable, and
restart:

```bash
export API_KEY="secret123"   # then: python app.py
```

### `Address already in use` / port 5000 busy

Another Flask instance is still running. Kill it, or start on another port:

```bash
flask --app app run --port 5001
```

### `json.decoder.JSONDecodeError` in tests

Don't run pytest from the repo root; run it from the folder containing the
test file (`programs/` or `mini_project/`) so the app module imports correctly.

## Status

- Books API: 6/6 tests passing
- Task Manager API: 14/14 tests passing
