import os
import psycopg2


def connect_db():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL تنظیم نشده است.")

    return psycopg2.connect(database_url)


def create_db():
    conn = connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id BIGSERIAL PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        conn.commit()
        cursor.close()

    finally:
        conn.close()


def delete_user(user_id):
    conn = connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM users WHERE id = %s",
            (user_id,)
        )

        deleted = cursor.rowcount

        conn.commit()
        cursor.close()

        if deleted:
            return True, "کاربر با موفقیت حذف شد."

        return False, "کاربر پیدا نشد."

    except Exception as e:
        conn.rollback()
        return False, f"خطا در حذف: {e}"

    finally:
         conn.close()