from fastapi import FastAPI
from database import get_db_connection

app = FastAPI(
    title="Health Tracker API",
    description="헬스 루틴 & 볼륨 트래커 백엔드",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "Health Tracker API 서버가 정상적으로 켜졌습니다!"}

# DB 연동 테스트용 API
@app.get("/test-db")
def test_database():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT version();") # 수퍼베이스 DB 버전 확인 쿼리
        db_version = cursor.fetchone()
        cursor.close()
        conn.close()
        return {"status": "success", "db_version": db_version}
    return {"status": "error", "message": "DB 연결에 실패했습니다."}