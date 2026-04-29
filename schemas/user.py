from pydantic import BaseModel, EmailStr

# 회원가입 시 프론트엔드에서 받아올 데이터의 형태 정의
class UserCreate(BaseModel):
    username: str
    email: EmailStr  # 이메일 형식이 아니면 자동으로 에러를 뱉어줌!

# DB에서 데이터를 조회해서 프론트엔드로 돌려줄 때의 형태 정의
class UserResponse(BaseModel):
    user_id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True