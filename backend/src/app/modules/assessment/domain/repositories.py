from abc import ABC, abstractmethod
from collections.abc import Sequence
from uuid import UUID

from app.modules.assessment.domain.entities import Exercise, EvaluationResult, StudentAnswer


class ExerciseRepository(ABC):
    @abstractmethod
    def create(self, exercise: Exercise) -> Exercise:
        raise NotImplementedError

    @abstractmethod
    def find_by_id(self, exercise_id: UUID) -> Exercise | None:
        raise NotImplementedError

    @abstractmethod
    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        competence_id: UUID | None = None,
        active_only: bool = True,
    ) -> Sequence[Exercise]:
        raise NotImplementedError


class StudentAnswerRepository(ABC):
    @abstractmethod
    def create(self, answer: StudentAnswer) -> StudentAnswer:
        raise NotImplementedError

    @abstractmethod
    def find_by_id(self, answer_id: UUID) -> StudentAnswer | None:
        raise NotImplementedError

    @abstractmethod
    def list_by_user(self, user_id: UUID) -> Sequence[StudentAnswer]:
        raise NotImplementedError

    @abstractmethod
    def mark_evaluated(self, answer: StudentAnswer) -> StudentAnswer:
        raise NotImplementedError


class EvaluationResultRepository(ABC):
    @abstractmethod
    def create(self, result: EvaluationResult) -> EvaluationResult:
        raise NotImplementedError

    @abstractmethod
    def find_by_answer_id(self, answer_id: UUID) -> EvaluationResult | None:
        raise NotImplementedError
