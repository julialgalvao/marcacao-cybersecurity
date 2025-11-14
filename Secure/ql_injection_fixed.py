import sqlite3


def login(username, password):
    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()
    # prepared statements / parametrized queries
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchone()

if __name__ == "__main__":
    print(login("admin", "senha123"))
