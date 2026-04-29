from fastapi import APIRouter
from schemas.workout import WorkoutLogCreate, WorkoutLogResponse
from crud import workout as workout_crud

router = APIRouter(prefix="/workouts", tags=["Workouts"])

@router.post("/", response_model=WorkoutLogResponse)
def log_workout(log: WorkoutLogCreate):
    return workout_crud.create_workout_log(
        log.user_id, log.exercise_id, log.weight, log.reps
    )