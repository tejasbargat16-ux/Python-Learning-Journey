import sqlite3

conn = sqlite3.connect("school.db")

with conn:   # success pe commit, error pe rollback
    cur = conn.execute("UPDATE students SET marks = ? WHERE name = ?", (80.0, "Amit"))
    print("Updated rows:", cur.rowcount)

    cur = conn.execute("DELETE FROM students WHERE name = ?", ("Tejas",))
    print("Deleted rows:", cur.rowcount)

print(conn.execute("SELECT * FROM students").fetchall())
conn.close()