from pydantic import BaseModel


class UserLearningSummaryResponse(BaseModel):
    total_competences: int
    competences_by_status: dict[str, int]
    total_routes: int
    total_exercises_submitted: int
    total_evaluations: int
    average_score: float | None
