from fastapi import FastAPI
# 각 폴더의 라우터들을 이름이 겹치지 않게 별명(as)을 붙여서 가져오는 게 제일 깔끔해!
from routers.user import router as user_router
from routers.exercise import router as exercise_router
from routers.workout import router as workout_router

app = FastAPI(
    title="Health Tracker API",
    description="지성이의 헬스 루틴 & 볼륨 트래커 백엔드",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "정리 정돈이 끝난 Health Tracker API입니다!"}

# 라우터 등록
app.include_router(user_router)
app.include_router(exercise_router)
app.include_router(workout_router)