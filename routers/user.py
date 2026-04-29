from fastapi import APIRouter, HTTPException
from schemas.user import UserCreate, UserResponse
from crud import user as user_crud

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate):
    # 중복 체크 로직을 CRUD 담당자에게 시킴
    db_user = user_crud.get_user_by_email_or_username(user.username, user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="이미 가입된 이메일이거나 사용 중인 닉네임입니다.")

    # 생성 로직도 CRUD 담당자에게 시킴
    return user_crud.create_user(user.username, user.email)