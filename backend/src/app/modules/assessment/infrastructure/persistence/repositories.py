from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.modules.assessment.domain.entities import (
    AnswerStatus,
    EvaluationLevel,
    EvaluationResult,
    Exercise,
    ExerciseDifficulty,
    ExerciseStatus,
    ExerciseType,
    StudentAnswer,
)
from app.modules.assessment.domain.errors import DuplicateEvaluationResultError
from app.modules.assessment.domain.repositories import (
    EvaluationResultRepository,
    ExerciseRepository,
    StudentAnswerRepository,
)
from app.modules.assessment.infrastructure.persistence.models import (
    AssessmentExerciseModel,
    EvaluationResultModel,
    StudentAnswerModel,
)


class SqlAlchemyExerciseRepository(ExerciseRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, exercise: Exercise) -> Exercise:
        model = AssessmentExerciseModel(
            id=exercise.id,
            competence_id=exercise.competence_id,
            title=exercise.title,
            instructions=exercise.instructions,
            exercise_type=exercise.exercise_type.value,
            difficulty=exercise.difficulty.value,
            status=exercise.status.value,
        )
        self._session.add(model)
        self._session.flush()
        self._session.refresh(model)
        return self._to_entity(model)

    def find_by_id(self, exercise_id: UUID) -> Exercise | None:
        model = self._session.get(AssessmentExerciseModel, exercise_id)
        return self._to_entity(model) if model else None

    def list_all(
        self,
        *,
        offset: int = 0,
        limit: int = 50,
        competence_id: UUID | None = None,
        active_only: bool = True,
    ) -> Sequence[Exercise]:
        stmt = select(AssessmentExerciseModel)
        if competence_id is not None:
            stmt = stmt.where(AssessmentExerciseModel.competence_id == competence_id)
        if active_only:
            stmt = stmt.where(AssessmentExerciseModel.status == ExerciseStatus.ACTIVE.value)
        stmt = stmt.order_by(AssessmentExerciseModel.created_at.desc()).offset(offset).limit(limit)
        return [self._to_entity(model) for model in self._session.scalars(stmt).all()]

    @staticmethod
    def _to_entity(model: AssessmentExerciseModel) -> Exercise:
        return Exercise(
            id=model.id,
            competence_id=model.competence_id,
            title=model.title,
            instructions=model.instructions,
            exercise_type=ExerciseType(model.exercise_type),
            difficulty=ExerciseDifficulty(model.difficulty),
            status=ExerciseStatus(model.status),
            created_at=model.created_at,
            updated_at=model.updated_at,
        )


class SqlAlchemyStudentAnswerRepository(StudentAnswerRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, answer: StudentAnswer) -> StudentAnswer:
        model = StudentAnswerModel(
            id=answer.id,
            exercise_id=answer.exercise_id,
            user_id=answer.user_id,
            answer_text=answer.answer_text,
            status=answer.status.value,
        )
        self._session.add(model)
        self._session.flush()
        self._session.refresh(model)
        return self._to_entity(model)

    def find_by_id(self, answer_id: UUID) -> StudentAnswer | None:
        model = self._session.get(StudentAnswerModel, answer_id)
        return self._to_entity(model) if model else None

    def list_by_user(self, user_id: UUID) -> Sequence[StudentAnswer]:
        models = self._session.scalars(
            select(StudentAnswerModel)
            .where(StudentAnswerModel.user_id == user_id)
            .order_by(StudentAnswerModel.submitted_at.desc())
        ).all()
        return [self._to_entity(model) for model in models]

    def mark_evaluated(self, answer: StudentAnswer) -> StudentAnswer:
        model = self._session.get(StudentAnswerModel, answer.id)
        if model is None:
            raise ValueError(f"Respuesta no encontrada: {answer.id}")
        model.status = AnswerStatus.EVALUATED.value
        self._session.flush()
        self._session.refresh(model)
        return self._to_entity(model)

    @staticmethod
    def _to_entity(model: StudentAnswerModel) -> StudentAnswer:
        return StudentAnswer(
            id=model.id,
            exercise_id=model.exercise_id,
            user_id=model.user_id,
            answer_text=model.answer_text,
            status=AnswerStatus(model.status),
            submitted_at=model.submitted_at,
            updated_at=model.updated_at,
        )


class SqlAlchemyEvaluationResultRepository(EvaluationResultRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, result: EvaluationResult) -> EvaluationResult:
        model = EvaluationResultModel(
            id=result.id,
            answer_id=result.answer_id,
            score=result.score,
            level=result.level.value,
            feedback_summary=result.feedback_summary,
        )
        self._session.add(model)
        try:
            self._session.flush()
        except IntegrityError as e:
            self._session.rollback()
            raise DuplicateEvaluationResultError(
                f"La respuesta ya tiene evaluacion: {result.answer_id}"
            ) from e
        self._session.refresh(model)
        return self._to_entity(model)

    def find_by_answer_id(self, answer_id: UUID) -> EvaluationResult | None:
        model = self._session.scalar(
            select(EvaluationResultModel).where(EvaluationResultModel.answer_id == answer_id)
        )
        return self._to_entity(model) if model else None

    @staticmethod
    def _to_entity(model: EvaluationResultModel) -> EvaluationResult:
        return EvaluationResult(
            id=model.id,
            answer_id=model.answer_id,
            score=model.score,
            level=EvaluationLevel(model.level),
            feedback_summary=model.feedback_summary,
            evaluated_at=model.evaluated_at,
        )
