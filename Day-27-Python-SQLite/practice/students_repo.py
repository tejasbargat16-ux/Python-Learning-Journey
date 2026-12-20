import sqlite3
from dataclasses import dataclass


@dataclass
class Student:
    roll: int
    name: str
    marks: float
    id: int | None = None


class StudentRepository:
    def __init__(self, db_path: str = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        with self.conn:
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    roll INTEGER NOT NULL UNIQUE,
                    name TEXT NOT NULL,
                    marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100)
                )
            """)

    @staticmethod
    def _to_student(row: sqlite3.Row) -> Student:
        return Student(
            roll=row["roll"], name=row["name"], marks=row["marks"], id=row["id"]
        )

    def add(self, student: Student) -> Student:
        try:
            with self.conn:
                cur = self.conn.execute(
                    "INSERT INTO students (roll, name, marks) VALUES (?, ?, ?)",
                    (student.roll, student.name, student.marks),
                )
        except sqlite3.IntegrityError as e:
            raise ValueError(f"Cannot add student: {e}") from e
        student.id = cur.lastrowid
        return student

    def get(self, roll: int) -> Student | None:
        row = self.conn.execute(
            "SELECT * FROM students WHERE roll = ?", (roll,)
        ).fetchone()
        return self._to_student(row) if row else None

    def list_all(self) -> list[Student]:
        rows = self.conn.execute("SELECT * FROM students ORDER BY roll").fetchall()
        return [self._to_student(r) for r in rows]

    def update_marks(self, roll: int, marks: float) -> bool:
        try:
            with self.conn:
                cur = self.conn.execute(
                    "UPDATE students SET marks = ? WHERE roll = ?", (marks, roll)
                )
        except sqlite3.IntegrityError as e:
            raise ValueError(f"Invalid marks: {e}") from e
        return cur.rowcount > 0

    def delete(self, roll: int) -> bool:
        with self.conn:
            cur = self.conn.execute("DELETE FROM students WHERE roll = ?", (roll,))
        return cur.rowcount > 0

    def close(self) -> None:
        self.conn.close()