
import hashlib
from pathlib import Path


def generate_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()


def is_valid_hash(password, password_hash):
    return generate_hash(password) == password_hash


def add_user(conn, username, password):
    password_hash = generate_hash(password)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash)
    )
    conn.commit()


def get_user(conn, username):
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )
    return cur.fetchone()


def get_all_users(conn):
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    return cur.fetchall()


def update_role(conn, username, role):
    cur = conn.cursor()
    cur.execute(
        "UPDATE users SET role = ? WHERE username = ?",
        (role, username)
    )
    conn.commit()


def delete_user(conn, username):
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )
    conn.commit()


def register_user(conn, username, password):
    if get_user(conn, username):
        return False

    add_user(conn, username, password)
    return True


def login_user(conn, username, password):
    user = get_user(conn, username)

    if user and is_valid_hash(password, user[2]):
        return user

    return None


def migrate_users_file(conn, filepath):
    filepath = Path(filepath)

    if not filepath.exists():
        return 0

    moved = 0

    with filepath.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            parts = line.split(",")

            if len(parts) >= 2:
                username = parts[0].strip()
                password = parts[1].strip()

                if not get_user(conn, username):
                    add_user(conn, username, password)
                    moved += 1

    conn.commit()
    return moved
