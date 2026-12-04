from database import connect_db as con
import sqlite3 as sq
def save_user(username,email,password):
    conn=con()
    conn.execute(
        "INSERT INTO users(username,email,password)VALUES (?,?,?)",(username,email,password)
    )
    conn.commit()
    conn.close()
    return True




def checker(username,password):
    conn=con()
    cursor=conn.cursor()
    query="""
    SELECT * FROM users
    WHERE username = ? AND  password =?
    """
    cursor.execute(query,(username ,password))
    user=cursor.fetchone()
    conn.close()
    if user:
        return True
    else:
        return False

def check_username(username):
    import sqlite3
    conn = sqlite3.connect('accounting.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    return True if user else False