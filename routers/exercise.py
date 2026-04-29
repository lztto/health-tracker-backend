from fastapi import APIRouter
from schemas.exercise import ExerciseCreate, ExerciseResponse
from crud import exercise as exercise_crud

router = APIRouter(prefix="/exercises", tags=["Exercises"])

@router.post("/", response_model=ExerciseResponse)
def add_exercise(ex: ExerciseCreate):
    return exercise_crud.create_exercise(ex.name, ex.category)