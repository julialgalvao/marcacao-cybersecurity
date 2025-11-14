import sqlite3

def get_user_data(logged_user_id, requested_id):
    if logged_user_id != requested_id:
        raise PermissionError("Acesso negado")

    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (requested_id,))
    return cursor.fetchone()

if __name__ == "__main__":
    # simula usuário logado com id 1 pedindo seus dados
    print(get_user_data(1, 1))
