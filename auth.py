from database import connect_db as con
import psycopg2


def save_user(username, email, password):
    conn = con()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO users (username, email, password)
            VALUES (%s, %s, %s)
            """,
            (username, email, password)
        )

        conn.commit()
        cursor.close()

        return True

    except psycopg2.IntegrityError:
        conn.rollback()
        return False

    finally:
        conn.close()


def checker(username, password):
    conn = con()

    try:
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT 1 FROM users
            WHERE username = %s AND password = %s
            """,
            (username, password)
        )

        user = cursor.fetchone()
        cursor.close()

        return user is not None

    finally:
        conn.close()


def check_username(username):
    conn = con()

    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT 1 FROM users WHERE username = %s",
            (username,)
        )

        user = cursor.fetchone()
        cursor.close()

        return user is not None

    finally:
        conn.close()
