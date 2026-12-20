import sqlite3

conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS students")
cur.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100)
    )
""")

cur.execute("INSERT INTO students (name, marks) VALUES (?, ?)", ("Amit", 72.5))
cur.executemany(
    "INSERT INTO students (name, marks) VALUES (?, ?)",
    [("Neha", 95.5), ("Tejas", 88.0)],
)

conn.commit()
print("Rows inserted by executemany:", cur.rowcount)
conn.close()