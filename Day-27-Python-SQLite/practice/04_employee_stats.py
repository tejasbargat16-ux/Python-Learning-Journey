import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON")

conn.executescript("""
    CREATE TABLE departments (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
    );
    CREATE TABLE employees (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        salary REAL NOT NULL CHECK (salary > 0),
        dept_id INTEGER NOT NULL REFERENCES departments(id)
    );
    INSERT INTO departments (name) VALUES ('Engineering'), ('HR'), ('Sales');
    INSERT INTO employees (name, salary, dept_id) VALUES
        ('Asha', 90000, 1), ('Bhavesh', 70000, 1),
        ('Chitra', 45000, 2), ('Deepak', 50000, 2),
        ('Esha', 60000, 3), ('Farhan', 40000, 3);
""")

print(f"{'Department':<12}{'Emp':>4}{'Avg salary':>12}")
rows = conn.execute("""
    SELECT d.name, COUNT(*), AVG(e.salary)
    FROM employees e
    JOIN departments d ON e.dept_id = d.id
    GROUP BY d.id
    ORDER BY AVG(e.salary) DESC
""").fetchall()
for dept, count, avg in rows:
    print(f"{dept:<12}{count:>4}{avg:>12,.2f}")

overall = conn.execute("SELECT AVG(salary) FROM employees").fetchone()[0]
print(f"\nOverall average: {overall:,.2f}")
print("Earning above average:")
for name, salary in conn.execute("""
    SELECT name, salary FROM employees
    WHERE salary > (SELECT AVG(salary) FROM employees)
    ORDER BY salary DESC
"""):
    print(f"  {name:<10}{salary:>10,.2f}")

try:
    conn.execute("INSERT INTO employees (name, salary, dept_id) VALUES ('Ghost', 30000, 99)")
except sqlite3.IntegrityError as e:
    print("\nRejected:", e)

conn.close()