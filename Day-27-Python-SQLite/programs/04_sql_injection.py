import sqlite3

conn = sqlite3.connect(":memory:")   # RAM mein temporary database
conn.execute("CREATE TABLE users (name TEXT, password TEXT)")
conn.execute("INSERT INTO users VALUES ('admin', 'secret123')")


def login_unsafe(name, password):
    query = f"SELECT * FROM users WHERE name = '{name}' AND password = '{password}'"
    return conn.execute(query).fetchone() is not None


def login_safe(name, password):
    query = "SELECT * FROM users WHERE name = ? AND password = ?"
    return conn.execute(query, (name, password)).fetchone() is not None


attack = "' OR '1'='1"
print("Unsafe, wrong password:", login_unsafe("admin", "wrong"))
print("Unsafe, attack input  :", login_unsafe("admin", attack))
print("Safe, attack input    :", login_safe("admin", attack))