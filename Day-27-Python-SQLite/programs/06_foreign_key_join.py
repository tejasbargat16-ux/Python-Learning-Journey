import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")   # SQLite mein default OFF hota hai

conn.executescript("""
    CREATE TABLE departments (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
    );
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        marks REAL,
        dept_id INTEGER NOT NULL REFERENCES departments(id)
    );
    INSERT INTO departments (name) VALUES ('ECE'), ('CSE');
    INSERT INTO students (name, marks, dept_id) VALUES
        ('Amit', 72.5, 1), ('Neha', 95.5, 2), ('Ravi', 64.0, 1), ('Tejas', 88.0, 1);
""")

rows = conn.execute("""
    SELECT d.name, COUNT(*) AS total, ROUND(AVG(s.marks), 2) AS avg_marks
    FROM students s
    JOIN departments d ON s.dept_id = d.id
    GROUP BY d.name
    ORDER BY avg_marks DESC
""").fetchall()

for dept, total, avg in rows:
    print(dept, total, avg)

try:
    conn.execute("INSERT INTO students (name, marks, dept_id) VALUES ('Ghost', 50, 99)")
except sqlite3.IntegrityError as e:
    print("Rejected:", e)

conn.close()