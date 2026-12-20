import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conn:
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            marks REAL CHECK (marks BETWEEN 0 AND 100)
        )
    """)

    with conn:
        conn.execute("INSERT INTO students (email, marks) VALUES (?, ?)", ("a@x.com", 70))

    for bad in [("a@x.com", 60), ("b@x.com", 150), (None, 50)]:
        try:
            with conn:
                conn.execute("INSERT INTO students (email, marks) VALUES (?, ?)", bad)
        except sqlite3.IntegrityError as e:
            print("Rejected:", e)

    row = conn.execute("SELECT * FROM students").fetchone()
    print(row["email"], row["marks"], dict(row))
    print("Total rows:", conn.execute("SELECT COUNT(*) FROM students").fetchone()[0])