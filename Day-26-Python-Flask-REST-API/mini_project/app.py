import functools
import hmac
import json
import logging
import os
from dataclasses import dataclass, asdict

from flask import Flask, jsonify, request, abort

app = Flask(__name__)
app.config["TASK_FILE"] = "tasks.json"

logger = logging.getLogger("task_api")
logger.setLevel(logging.INFO)


# ---------- Logging (Day 24) ----------
def setup_logging() -> None:
    if logger.handlers:
        return
    handler = logging.FileHandler("api.log", encoding="utf-8")
    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(message)s", "%Y-%m-%d %H:%M:%S")
    )
    logger.addHandler(handler)


@app.after_request
def log_request(response):
    logger.info("%s %s -> %s", request.method, request.path, response.status_code)
    return response


# ---------- Model + storage (Day 18 + 22) ----------
@dataclass
class Task:
    id: int
    title: str
    done: bool = False


def load_tasks() -> list[Task]:
    path = app.config["TASK_FILE"]
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [Task(**d) for d in json.load(f)]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, TypeError):
        backup = path + ".bak"
        os.replace(path, backup)          # purana data delete nahi hota
        logger.error("%s corrupted, backed up to %s", path, backup)
        return []


def save_tasks(tasks: list[Task]) -> None:
    with open(app.config["TASK_FILE"], "w", encoding="utf-8") as f:
        json.dump([asdict(t) for t in tasks], f, indent=4)


def find_task(tasks: list[Task], task_id: int) -> Task | None:
    return next((t for t in tasks if t.id == task_id), None)


def json_body() -> dict:
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


def valid_title(value) -> bool:
    return isinstance(value, str) and value.strip() != ""


# ---------- API key decorator (Day 20 + 25) ----------
def require_api_key(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        expected = os.environ.get("API_KEY")
        if not expected:
            logger.error("API_KEY environment variable is not set")
            return jsonify({"error": "Server API key is not configured"}), 500

        provided = request.headers.get("X-API-Key", "")
        if not hmac.compare_digest(provided.encode(), expected.encode()):
            return jsonify({"error": "Invalid or missing API key"}), 401
        return func(*args, **kwargs)
    return wrapper


# ---------- Routes ----------
@app.get("/api/tasks")
def list_tasks():
    tasks = load_tasks()
    done_param = request.args.get("done")
    if done_param is not None:
        if done_param.lower() not in ("true", "false"):
            return jsonify({"error": "done must be 'true' or 'false'"}), 400
        wanted = done_param.lower() == "true"
        tasks = [t for t in tasks if t.done == wanted]
    return jsonify([asdict(t) for t in tasks])


@app.get("/api/tasks/<int:task_id>")
def get_task(task_id):
    task = find_task(load_tasks(), task_id)
    if task is None:
        abort(404)
    return jsonify(asdict(task))


@app.post("/api/tasks")
@require_api_key
def create_task():
    data = json_body()
    title = data.get("title")
    done = data.get("done", False)

    if not valid_title(title):
        return jsonify({"error": "title is required"}), 400
    if not isinstance(done, bool):
        return jsonify({"error": "done must be true or false"}), 400

    tasks = load_tasks()
    new_id = max((t.id for t in tasks), default=0) + 1
    task = Task(new_id, title.strip(), done)
    tasks.append(task)
    save_tasks(tasks)
    return jsonify(asdict(task)), 201


@app.put("/api/tasks/<int:task_id>")
@require_api_key
def update_task(task_id):
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if task is None:
        abort(404)

    data = json_body()
    if "title" in data:
        if not valid_title(data["title"]):
            return jsonify({"error": "title cannot be empty"}), 400
        task.title = data["title"].strip()
    if "done" in data:
        if not isinstance(data["done"], bool):
            return jsonify({"error": "done must be true or false"}), 400
        task.done = data["done"]

    save_tasks(tasks)
    return jsonify(asdict(task))


@app.delete("/api/tasks/<int:task_id>")
@require_api_key
def delete_task(task_id):
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if task is None:
        abort(404)
    tasks.remove(task)
    save_tasks(tasks)
    return "", 204


# ---------- Error handlers ----------
@app.errorhandler(400)
def bad_request(error):
    return jsonify({"error": "Bad request"}), 400


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not found"}), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error": "Method not allowed"}), 405


if __name__ == "__main__":
    setup_logging()
    if not os.environ.get("API_KEY"):
        print("Warning: API_KEY is not set. Write endpoints will return 500.")
    app.run(debug=True)