import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute(
    "CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL)"
)

with conn:
    conn.executemany(
        "INSERT INTO books (title, author) VALUES (?, ?)",
        [
            ("Python Crash Course", "Eric Matthes"),
            ("Fluent Python", "Luciano Ramalho"),
            ("Clean Code", "Robert C. Martin"),
            ("Head First Java", "Kathy Sierra"),
            ("100% Python", "Sam Lee"),
        ],
    )


def escape_like(text):
    # % aur _ LIKE ke wildcard hain, unhe normal character banao
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def search(keyword):
    keyword = keyword.strip()
    if not keyword:
        return []
    pattern = f"%{escape_like(keyword)}%"   # f-string sirf pattern (data) banata hai, SQL nahi
    return conn.execute(
        """
        SELECT title, author FROM books
        WHERE title LIKE ? ESCAPE '\\' OR author LIKE ? ESCAPE '\\'
        ORDER BY title
        """,
        (pattern, pattern),
    ).fetchall()


def show(keyword):
    results = search(keyword)
    print(f"Search '{keyword}': {len(results)} result(s)")
    for r in results:
        print(f"  - {r['title']} by {r['author']}")


show("python")
show("MARTIN")
show("%")
show("xyz")
show("x'; DROP TABLE books; --")

print("Books still in table:", conn.execute("SELECT COUNT(*) FROM books").fetchone()[0])
conn.close()