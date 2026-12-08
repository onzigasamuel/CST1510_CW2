from app_model.db import get_connection

def add_user(username, password):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )

    connection.commit()
    connection.close()

def get_users():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    connection.close()
    return users

def find_user(username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()
    connection.close()

    return user

def update_username(old_username, new_username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE users SET username = ? WHERE username = ?",
        (new_username, old_username)
    )

    connection.commit()
    connection.close()

def delete_user(username):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )

    connection.commit()
    connection.close()