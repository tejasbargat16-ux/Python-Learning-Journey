import sqlite3

conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("SELECT id, name, marks FROM students ORDER BY marks DESC")
for row in cur.fetchall():
    print(row)

cur.execute("SELECT name FROM students WHERE marks > ?", (80,))
print([r[0] for r in cur.fetchall()])

cur.execute("SELECT COUNT(*), AVG(marks), MAX(marks) FROM students")
count, avg, best = cur.fetchone()
print(f"Count={count}, Avg={avg:.2f}, Best={best}")

conn.close()