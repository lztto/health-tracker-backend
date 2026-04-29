from pydantic import BaseModel
from datetime import datetime

class WorkoutLogCreate(BaseModel):
    user_id: int
    exercise_id: int
    weight: float
    reps: int

class WorkoutLogResponse(BaseModel):
    id: int
    user_id: int
    exercise_id: int
    weight: float
    reps: int
    created_at: datetime

    class Config:
        from_attributes = True