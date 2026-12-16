import argparse
import json
import logging
import os
import sys
from dataclasses import dataclass, asdict

TASK_FILE = "tasks.json"
LOG_FILE = "tracker.log"

logger = logging.getLogger("tracker")


@dataclass
class Task:
    id: int
    title: str
    done: bool = False


# ---------- Logging setup ----------
def setup_logging(verbose: bool) -> None:
    logger.setLevel(logging.DEBUG)

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s", "%Y-%m-%d %H:%M:%S"
        )
    )
    logger.addHandler(file_handler)

    if verbose:  # terminal pe logs sirf --verbose pe
        console = logging.StreamHandler()
        console.setLevel(logging.DEBUG)
        console.setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
        logger.addHandler(console)


# ---------- Storage ----------
def load_tasks() -> list[Task]:
    try:
        with open(TASK_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        tasks = [Task(**d) for d in data]
        logger.debug("Loaded %d tasks from %s", len(tasks), TASK_FILE)
        return tasks
    except FileNotFoundError:
        logger.debug("%s not found, starting with empty list", TASK_FILE)
        return []
    except (json.JSONDecodeError, TypeError):
        backup = TASK_FILE + ".bak"
        logger.error("%s is corrupted. Backed up to %s", TASK_FILE, backup)
        os.replace(TASK_FILE, backup)  # purana data delete nahi hoga
        print(f"Warning: {TASK_FILE} was corrupted. Saved a copy as {backup}.")
        return []


def save_tasks(tasks: list[Task]) -> None:
    with open(TASK_FILE, "w", encoding="utf-8") as f:
        json.dump([asdict(t) for t in tasks], f, indent=4)
    logger.debug("Saved %d tasks", len(tasks))


def find_task(tasks: list[Task], task_id: int) -> Task | None:
    for t in tasks:
        if t.id == task_id:
            return t
    return None


# ---------- Commands ----------
def cmd_add(args, tasks: list[Task]) -> int:
    title = args.title.strip()
    if not title:
        logger.warning("Empty title rejected")
        print("Title cannot be empty.")
        return 1
    new_id = max((t.id for t in tasks), default=0) + 1
    tasks.append(Task(new_id, title))
    save_tasks(tasks)
    logger.info("Added task #%d: %s", new_id, title)
    print(f"Task #{new_id} added: {title}")
    return 0


def cmd_list(args, tasks: list[Task]) -> int:
    if not tasks:
        print("No tasks yet.")
    for t in tasks:
        mark = "x" if t.done else " "
        print(f"[{mark}] {t.id}. {t.title}")
    logger.info("Listed %d tasks", len(tasks))
    return 0


def cmd_done(args, tasks: list[Task]) -> int:
    task = find_task(tasks, args.task_id)
    if task is None:
        logger.warning("Task #%d not found (done)", args.task_id)
        print(f"Task #{args.task_id} not found.")
        return 1
    if task.done:
        logger.info("Task #%d was already done", task.id)
        print(f"Task #{task.id} is already done.")
        return 0
    task.done = True
    save_tasks(tasks)
    logger.info("Completed task #%d: %s", task.id, task.title)
    print(f"Task #{task.id} marked as done.")
    return 0


def cmd_delete(args, tasks: list[Task]) -> int:
    task = find_task(tasks, args.task_id)
    if task is None:
        logger.warning("Task #%d not found (delete)", args.task_id)
        print(f"Task #{args.task_id} not found.")
        return 1
    tasks.remove(task)
    save_tasks(tasks)
    logger.info("Deleted task #%d: %s", task.id, task.title)
    print(f"Task #{task.id} deleted.")
    return 0


# ---------- CLI ----------
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLI Task Tracker")
    # --verbose subcommand se PEHLE aana chahiye
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Show debug logs in terminal"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("title", help='Task title (quotes mein likho)')
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="Show all tasks")
    p_list.set_defaults(func=cmd_list)

    p_done = sub.add_parser("done", help="Mark a task as done")
    p_done.add_argument("task_id", type=int)
    p_done.set_defaults(func=cmd_done)

    p_del = sub.add_parser("delete", help="Delete a task")
    p_del.add_argument("task_id", type=int)
    p_del.set_defaults(func=cmd_delete)

    return parser


def main() -> None:
    args = build_parser().parse_args()
    setup_logging(args.verbose)
    tasks = load_tasks()
    sys.exit(args.func(args, tasks))


if __name__ == "__main__":
    main()