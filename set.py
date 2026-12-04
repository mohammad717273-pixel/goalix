from database import connect_db

def check_username(username):
    conn = connect_db()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE username = %s",
            (username,)
        )
        user = cursor.fetchone()
        cursor.close()
        return user is not None
    finally:
        conn.close()


def check_username2(email):
    conn = connect_db()
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )
        user = cursor.fetchone()
        cursor.close()
        return user is not None
    finally:
        conn.close()