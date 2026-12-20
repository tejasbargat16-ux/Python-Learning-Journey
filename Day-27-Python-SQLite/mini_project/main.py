import json
import logging
import sqlite3

from db import Database

DB_PATH = "students.db"
OLD_JSON = "students.json"
EXPORT_JSON = "students_export.json"

logger = logging.getLogger("student_db")

MENU = """
===== Student Record Manager v3 (SQLite) =====
1. Add student
2. View all
3. Find by roll
4. Update marks
5. Delete student
6. Search by name
7. Show topper
8. Department averages
9. Import from JSON
10. Export to JSON
0. Exit"""


def setup_logging() -> None:
    handler = logging.FileHandler("db.log", encoding="utf-8")
    handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(message)s", "%Y-%m-%d %H:%M:%S")
    )
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)


def read_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Please enter a valid whole number.")
        return None


def read_float(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Please enter a valid number.")
        return None


def print_students(students) -> None:
    if not students:
        print("No records found.")
        return
    print(f"\n{'Roll':<6}{'Name':<16}{'Marks':<8}{'Dept'}")
    print("-" * 42)
    for s in students:
        print(f"{s.roll:<6}{s.name:<16}{s.marks:<8}{s.dept}")


# ---------- Actions: har action apni alag transaction mein ----------
def add_student_action() -> None:
    roll = read_int("Roll number: ")
    if roll is None:
        return
    name = input("Name: ")
    marks = read_float("Marks (0-100): ")
    if marks is None:
        return
    dept = input("Department (e.g. ECE): ")
    try:
        with Database(DB_PATH) as db:
            db.add_student(roll, name, marks, dept)
        print(f"Student {name.strip()} added.")
    except ValueError as e:
        print("Error:", e)


def view_all_action() -> None:
    with Database(DB_PATH) as db:
        print_students(db.list_students())


def find_student_action() -> None:
    roll = read_int("Roll number: ")
    if roll is None:
        return
    with Database(DB_PATH) as db:
        student = db.get_by_roll(roll)
    print_students([student] if student else [])


def update_marks_action() -> None:
    roll = read_int("Roll number: ")
    if roll is None:
        return
    marks = read_float("New marks (0-100): ")
    if marks is None:
        return
    try:
        with Database(DB_PATH) as db:
            updated = db.update_marks(roll, marks)
        print("Marks updated." if updated else f"Roll {roll} not found.")
    except ValueError as e:
        print("Error:", e)


def delete_student_action() -> None:
    roll = read_int("Roll number: ")
    if roll is None:
        return
    if input(f"Delete roll {roll}? (y/n): ").strip().lower() != "y":
        print("Cancelled.")
        return
    with Database(DB_PATH) as db:
        deleted = db.delete_student(roll)
    print("Student deleted." if deleted else f"Roll {roll} not found.")


def search_action() -> None:
    keyword = input("Name contains: ")
    with Database(DB_PATH) as db:
        print_students(db.search_by_name(keyword))


def topper_action() -> None:
    with Database(DB_PATH) as db:
        topper = db.topper()
    if topper:
        print(f"Topper: {topper.name} (roll {topper.roll}, {topper.dept}) with {topper.marks} marks")
    else:
        print("No records found.")


def dept_averages_action() -> None:
    with Database(DB_PATH) as db:
        rows = db.dept_averages()
    if not rows:
        print("No records found.")
        return
    print(f"\n{'Dept':<12}{'Count':>6}{'Avg marks':>11}")
    for dept, total, avg in rows:
        print(f"{dept:<12}{total:>6}{avg:>11.2f}")


def import_action() -> None:
    path = input(f"JSON file [{OLD_JSON}]: ").strip() or OLD_JSON
    try:
        with Database(DB_PATH) as db:
            imported, skipped = db.import_json(path)
        print(f"Imported {imported} student(s), skipped {skipped}.")
    except FileNotFoundError:
        print(f"File not found: {path}")
    except json.JSONDecodeError:
        print(f"{path} is not valid JSON.")
    except ValueError as e:
        print("Error:", e)


def export_action() -> None:
    with Database(DB_PATH) as db:
        count = db.export_json(EXPORT_JSON)
    print(f"Exported {count} student(s) to {EXPORT_JSON}")


def main() -> None:
    setup_logging()
    actions = {
        "1": add_student_action,
        "2": view_all_action,
        "3": find_student_action,
        "4": update_marks_action,
        "5": delete_student_action,
        "6": search_action,
        "7": topper_action,
        "8": dept_averages_action,
        "9": import_action,
        "10": export_action,
    }

    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice.")
            continue
        try:
            action()
        except sqlite3.Error as e:
            logger.exception("Database error")
            print("Database error:", e)


if __name__ == "__main__":
    main()