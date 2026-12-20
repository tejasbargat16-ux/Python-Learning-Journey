import json
import logging
import math
import sqlite3
from dataclasses import asdict, dataclass

from pathlib import Path

logger = logging.getLogger("student_db")


@dataclass
class Student:
    roll: int
    name: str
    marks: float
    dept: str


def _validate_roll(roll: int) -> int:
    if isinstance(roll, bool) or not isinstance(roll, int) or roll <= 0:
        raise ValueError("Roll number must be a positive integer.")
    return roll


def _validate_name(name: str) -> str:
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name cannot be empty.")
    return name.strip()


def _validate_marks(marks: float) -> float:
    if (
        isinstance(marks, bool)
        or not isinstance(marks, (int, float))
        or not math.isfinite(marks)
        or not (0 <= marks <= 100)
    ):
        raise ValueError("Marks must be a finite number between 0 and 100.")
    return float(marks)


def _normalize_dept(dept: str | None) -> str:
    if dept is None:
        return "General"
    if not isinstance(dept, str):
        raise ValueError("Department must be a string.")
    return dept.strip() or "General"


class Database:
    """Context-managed SQLite layer for student records."""

    def __init__(self, db_path: str = "students.db") -> None:
        self.db_path = db_path
        self.conn: sqlite3.Connection | None = None

    def __enter__(self) -> "Database":
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100),
                dept TEXT NOT NULL DEFAULT 'General'
            )
        """)
        self.conn.commit()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        if self.conn is None:
            return
        try:
            if exc_type is None:
                self.conn.commit()
            else:
                self.conn.rollback()
        finally:
            self.conn.close()
            self.conn = None

    @staticmethod
    def _to_student(row: sqlite3.Row) -> Student:
        return Student(
            roll=row["roll"],
            name=row["name"],
            marks=row["marks"],
            dept=row["dept"],
        )

    def _require_conn(self) -> sqlite3.Connection:
        if self.conn is None:
            raise RuntimeError("Database must be used inside a 'with' block.")
        return self.conn

    def add_student(
        self, roll: int, name: str, marks: float, dept: str = "General"
    ) -> Student:
        conn = self._require_conn()
        clean_roll = _validate_roll(roll)
        clean_name = _validate_name(name)
        clean_marks = _validate_marks(marks)
        clean_dept = _normalize_dept(dept)

        try:
            conn.execute(
                "INSERT INTO students (roll, name, marks, dept) VALUES (?, ?, ?, ?)",
                (clean_roll, clean_name, clean_marks, clean_dept),
            )
        except sqlite3.IntegrityError as e:
            raise ValueError(f"Student with roll {clean_roll} already exists.") from e

        logger.info("Added student roll=%d name=%s", clean_roll, clean_name)
        return Student(clean_roll, clean_name, clean_marks, clean_dept)

    def get_by_roll(self, roll: int) -> Student | None:
        conn = self._require_conn()
        row = conn.execute(
            "SELECT roll, name, marks, dept FROM students WHERE roll = ?",
            (roll,),
        ).fetchone()
        return self._to_student(row) if row else None

    def list_students(self) -> list[Student]:
        conn = self._require_conn()
        rows = conn.execute(
            "SELECT roll, name, marks, dept FROM students ORDER BY roll ASC"
        ).fetchall()
        return [self._to_student(r) for r in rows]

    def update_marks(self, roll: int, marks: float) -> bool:
        conn = self._require_conn()
        clean_marks = _validate_marks(marks)
        cur = conn.execute(
            "UPDATE students SET marks = ? WHERE roll = ?",
            (clean_marks, roll),
        )
        if cur.rowcount > 0:
            logger.info("Updated marks for roll=%d to %.2f", roll, clean_marks)
            return True
        return False

    def delete_student(self, roll: int) -> bool:
        conn = self._require_conn()
        cur = conn.execute("DELETE FROM students WHERE roll = ?", (roll,))
        if cur.rowcount > 0:
            logger.info("Deleted student roll=%d", roll)
            return True
        return False

    def search_by_name(self, keyword: str) -> list[Student]:
        conn = self._require_conn()
        escaped = (
            keyword.replace("\\", "\\\\")
            .replace("%", "\\%")
            .replace("_", "\\_")
        )
        rows = conn.execute(
            """
            SELECT roll, name, marks, dept
            FROM students
            WHERE LOWER(name) LIKE LOWER(?) ESCAPE '\\'
            ORDER BY roll ASC
            """,
            (f"%{escaped}%",),
        ).fetchall()
        return [self._to_student(r) for r in rows]

    def topper(self) -> Student | None:
        conn = self._require_conn()
        row = conn.execute(
            """
            SELECT roll, name, marks, dept
            FROM students
            ORDER BY marks DESC, roll ASC
            LIMIT 1
            """
        ).fetchone()
        return self._to_student(row) if row else None

    def dept_averages(self) -> list[tuple[str, int, float]]:
        conn = self._require_conn()
        rows = conn.execute(
            """
            SELECT dept, COUNT(*) AS total, ROUND(AVG(marks), 2) AS avg_marks
            FROM students
            GROUP BY dept COLLATE NOCASE
            ORDER BY dept COLLATE NOCASE ASC
            """
        ).fetchall()
        return [(row["dept"], row["total"], row["avg_marks"]) for row in rows]

    def export_json(self, path: str) -> int:
        students = self.list_students()
        payload = [asdict(s) for s in students]
        Path(path).write_text(json.dumps(payload, indent=2), encoding="utf-8")
        logger.info("Exported %d student(s) to %s", len(students), path)
        return len(students)

    def import_json(self, path: str) -> tuple[int, int]:
        raw = Path(path).read_text(encoding="utf-8")
        data = json.loads(raw)
        if not isinstance(data, list):
            raise ValueError("JSON file must contain a list of student records.")

        imported = 0
        skipped = 0
        for item in data:
            if not isinstance(item, dict):
                skipped += 1
                continue
            try:
                self.add_student(
                    item.get("roll"),
                    item.get("name"),
                    item.get("marks"),
                    item.get("dept") or "General",
                )
                imported += 1
            except (ValueError, TypeError):
                skipped += 1

        logger.info("Imported %d, skipped %d from %s", imported, skipped, path)
        return imported, skipped
