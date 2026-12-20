import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE accounts (
        id INTEGER PRIMARY KEY,
        owner TEXT NOT NULL,
        balance REAL NOT NULL CHECK (balance >= 0)
    )
""")
with conn:
    conn.executemany(
        "INSERT INTO accounts (owner, balance) VALUES (?, ?)",
        [("Amit", 1000.0), ("Neha", 500.0)],
    )


def balances():
    return dict(conn.execute("SELECT owner, balance FROM accounts ORDER BY id").fetchall())


def transfer(from_id, to_id, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if from_id == to_id:
        raise ValueError("Cannot transfer to the same account")

    with conn:   # dono updates ek transaction: ya dono honge, ya koi nahi
        cur = conn.execute(
            "UPDATE accounts SET balance = balance - ? WHERE id = ? AND balance >= ?",
            (amount, from_id, amount),
        )
        if cur.rowcount == 0:
            raise ValueError("Insufficient funds or sender account not found")

        cur = conn.execute(
            "UPDATE accounts SET balance = balance + ? WHERE id = ?",
            (amount, to_id),
        )
        if cur.rowcount == 0:
            raise ValueError("Receiver account not found")


print("Start      :", balances())

transfer(1, 2, 300)
print("After 300  :", balances())

for args in [(1, 2, 5000), (1, 99, 100), (1, 2, -5)]:
    try:
        transfer(*args)
    except ValueError as e:
        print(f"Failed {args}: {e}")
    print("Balances   :", balances())

conn.close()