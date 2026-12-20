import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        price REAL NOT NULL CHECK (price > 0)
    )
""")

books = [
    ("Python Crash Course", "Eric Matthes", 599.0),
    ("Clean Code", "Robert C. Martin", 850.0),
    ("Automate the Boring Stuff", "Al Sweigart", 499.5),
    ("Fluent Python", "Luciano Ramalho", 1200.0),
    ("Head First Java", "Kathy Sierra", 700.0),
]

with conn:
    conn.executemany(
        "INSERT INTO books (title, author, price) VALUES (?, ?, ?)", books
    )

print(f"{'Title':<28}{'Author':<20}{'Price':>8}")
print("-" * 56)
for title, author, price in conn.execute(
    "SELECT title, author, price FROM books ORDER BY price"
):
    print(f"{title:<28}{author:<20}{price:>8.2f}")

total = conn.execute("SELECT SUM(price) FROM books").fetchone()[0]
print("-" * 56)
print(f"{'Total value':<48}{total:>8.2f}")

try:
    with conn:
        conn.execute(
            "INSERT INTO books (title, author, price) VALUES (?, ?, ?)",
            ("Free Book", "Nobody", 0),
        )
except sqlite3.IntegrityError as e:
    print("Rejected:", e)

conn.close()