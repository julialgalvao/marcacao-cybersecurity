import sqlite3

def get_user_data(user_id):
    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()

if __name__ == "__main__":
    # simula requester fornecendo id arbitrário
    print(get_user_data(2))
