from database import get_db_connection

def get_user_by_email_or_username(username: str, email: str):
    conn = get_db_connection()
    if not conn: return None
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users WHERE email = %s OR username = %s", (email, username))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user

def create_user(username: str, email: str):
    conn = get_db_connection()
    if not conn: return None
    try:
        cursor = conn.cursor()
        insert_query = """
            INSERT INTO users (username, email)
            VALUES (%s, %s) RETURNING user_id, username, email;
        """
        cursor.execute(insert_query, (username, email))
        new_user = cursor.fetchone()
        conn.commit()
        return new_user
    finally:
        cursor.close()
        conn.close()