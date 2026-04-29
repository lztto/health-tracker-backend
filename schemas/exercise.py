from pydantic import BaseModel
from typing import Optional

class ExerciseCreate(BaseModel):
    name: str
    category: Optional[str] = None

class ExerciseResponse(BaseModel):
    id: int
    name: str
    category: Optional[str]

    class Config:
        from_attributes = True