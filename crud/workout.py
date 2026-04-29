from database import get_db_connection

def create_workout_log(user_id: int, exercise_id: int, weight: float, reps: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = """
        INSERT INTO workout_logs (user_id, exercise_id, weight, reps)
        VALUES (%s, %s, %s, %s) RETURNING *;
    """
    cursor.execute(query, (user_id, exercise_id, weight, reps))
    new_log = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    return new_log