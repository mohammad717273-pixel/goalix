import sqlite3 as sq
name='accounting.db'

def connect_db():
 return sq.connect(name)

def create_db():
 conn = connect_db()
 conn.execute("""
      CREATE TABLE IF NOT EXISTS users(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
       username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
         password TEXT NOT NULL )
 """)

 conn.commit()
 conn.close()

def delete_user(user_id):
    """حذف کاربر با آیدی مشخص و ریست کردن شمارنده آیدی"""
    try:
        conn = connect_db() 
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='users'")
        
        conn.commit()
        conn.close()
        return True, "کاربر با موفقیت حذف شد."
        
    except Exception as e:
        return False, f"خطا در حذف: {e}"



with sq.connect(name) as conn:
    conn.execute("DELETE FROM remember_tokens")

print("تمام توکن‌ها حذف شدند!")