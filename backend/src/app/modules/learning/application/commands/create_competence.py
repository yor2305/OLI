from app.modules.learning.application.dto.competence_dto import (
    CompetenceDTO,
    CreateCompetenceDTO,
)
from app.modules.learning.application.errors import CompetenceCodeAlreadyExistsError
from app.modules.learning.domain.entities import Competence
from app.modules.learning.domain.errors import DuplicateCompetenceCodeError
from app.modules.learning.domain.repositories import CompetenceRepository


class CreateCompetenceUseCase:
    def __init__(self, competence_repository: CompetenceRepository) -> None:
        self._competence_repository = competence_repository

    def execute(self, dto: CreateCompetenceDTO) -> CompetenceDTO:
        code = dto.code.strip().upper()
        domain = dto.domain.strip().upper()
        existing = self._competence_repository.find_by_code(code)
        if existing is not None:
            raise CompetenceCodeAlreadyExistsError(f"La competencia {code} ya existe")

        competence = Competence(
            code=code,
            name=dto.name.strip(),
            description=dto.description.strip(),
            domain=domain,
            level=dto.level,
        )
        try:
            created = self._competence_repository.create(competence)
        except DuplicateCompetenceCodeError as e:
            raise CompetenceCodeAlreadyExistsError(str(e)) from e
        return CompetenceDTO.from_entity(created)
