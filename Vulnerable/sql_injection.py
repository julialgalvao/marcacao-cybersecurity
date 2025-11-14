import sqlite3

def login(username, password):
    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()
    # código vulnerável: concatenação direta
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone()

if __name__ == "__main__":
    print(login("admin", "' OR '1'='1"))
