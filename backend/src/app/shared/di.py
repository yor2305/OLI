"""Composition root for cross-module dependency injection.

Factories that wire dependencies across bounded contexts
live here instead of in module-level presentation layers.
"""
from fastapi import Depends
from sqlalchemy.orm import Session

from app.modules.assessment.application.commands.evaluate_and_sync_progress import (
    EvaluateAndSyncProgressUseCase,
)
from app.modules.assessment.infrastructure.persistence.repositories import (
    SqlAlchemyEvaluationResultRepository,
    SqlAlchemyExerciseRepository,
    SqlAlchemyStudentAnswerRepository,
)
from app.modules.learning.application.commands.update_learning_progress import (
    UpdateLearningProgressUseCase,
)
from app.modules.learning.application.services.progress_sync import (
    LearningProgressSyncService,
)
from app.modules.learning.infrastructure.persistence.repositories import (
    SqlAlchemyLearningProgressRepository,
)
from app.shared.db.session import get_db_session


def get_evaluate_and_sync_progress_use_case(
    session: Session = Depends(get_db_session),
) -> EvaluateAndSyncProgressUseCase:
    progress_repository = SqlAlchemyLearningProgressRepository(session)
    return EvaluateAndSyncProgressUseCase(
        answer_repository=SqlAlchemyStudentAnswerRepository(session),
        result_repository=SqlAlchemyEvaluationResultRepository(session),
        exercise_repository=SqlAlchemyExerciseRepository(session),
        progress_sync=LearningProgressSyncService(
            progress_repository=progress_repository,
            update_progress_use_case=UpdateLearningProgressUseCase(progress_repository),
        ),
    )
