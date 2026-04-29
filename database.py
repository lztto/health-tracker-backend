import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    try:
        # URL 방식 대신 파라미터로 하나씩 꽂아주는 방식이야
        conn = psycopg2.connect(
            host="aws-1-ap-southeast-2.pooler.supabase.com",
            port="6543",
            database="postgres",
            user="postgres.xpnularpbhjizfhoorlh", # 아이디
            password="leejisung12!", # 여기에 직접 넣거나 os.getenv 쓰기
            cursor_factory=RealDictCursor,
            connect_timeout=10 # 10초 동안 응답 없으면 타임아웃
        )
        return conn
    except Exception as e:
        print(f"❌ DB 연결 실패 상세 정보: {e}")
        return None