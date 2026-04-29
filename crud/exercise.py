from database import get_db_connection

def create_exercise(name: str, category: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO exercises (name, category) VALUES (%s, %s) RETURNING *",
        (name, category)
    )
    new_ex = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    return new_ex