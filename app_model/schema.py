from app_model.users import generate_hash

def create_user_table(conn):
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    """)

    columns = [
        row[1] for row in cur.execute("PRAGMA table_info(users)").fetchall()
    ]

    if "password_hash" not in columns:
        cur.execute("ALTER TABLE users ADD COLUMN password_hash TEXT")

    if "role" not in columns:
        cur.execute(
            "ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'user'"
        )
    if "password" in columns:
        cur.execute("""
            SELECT id, password
            FROM users
            WHERE password_hash IS NULL OR password_hash = ''
        """)

        old_users = cur.fetchall()

        for user_id, old_password in old_users:
            if old_password is not None:
                password_hash = generate_hash(old_password)

                cur.execute("""
                    UPDATE users
                    SET password_hash = ?
                    WHERE id = ?
                """, (password_hash, user_id))

    conn.commit()
