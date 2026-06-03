from collections.abc import Sequence
from typing import Protocol
from uuid import UUID

from app.modules.assessment.domain.entities import Exercise, EvaluationResult, StudentAnswer


class ExerciseRepository(Protocol):
    def create(self, exercise: Exercise) -> Exercise:
        ...

    def find_by_id(self, exercise_id: UUID) -> Exercise | None:
        ...

    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        competence_id: UUID | None = None,
        active_only: bool = True,
    ) -> Sequence[Exercise]: ...


class StudentAnswerRepository(Protocol):
    def create(self, answer: StudentAnswer) -> StudentAnswer:
        ...

    def find_by_id(self, answer_id: UUID) -> StudentAnswer | None:
        ...

    def list_by_user(self, user_id: UUID) -> Sequence[StudentAnswer]:
        ...

    def mark_evaluated(self, answer: StudentAnswer) -> StudentAnswer:
        ...


class EvaluationResultRepository(Protocol):
    def create(self, result: EvaluationResult) -> EvaluationResult:
        ...

    def find_by_answer_id(self, answer_id: UUID) -> EvaluationResult | None:
        ...
