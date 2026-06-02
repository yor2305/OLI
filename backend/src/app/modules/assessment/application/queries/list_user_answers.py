from collections.abc import Sequence
from uuid import UUID

from app.modules.assessment.application.dto.assessment_dto import StudentAnswerDTO
from app.modules.assessment.domain.repositories import StudentAnswerRepository


class ListUserAnswersUseCase:
    def __init__(self, answer_repository: StudentAnswerRepository) -> None:
        self._answer_repository = answer_repository

    def execute(self, user_id: UUID) -> Sequence[StudentAnswerDTO]:
        return [StudentAnswerDTO.from_entity(answer) for answer in self._answer_repository.list_by_user(user_id)]
