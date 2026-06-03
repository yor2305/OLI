from app.shared.errors import OLIConflictError, OLINotFoundError


class CompetenceCodeAlreadyExistsError(OLIConflictError):
    """Raised when a competence code is already registered."""


class CompetenceNotFoundError(OLINotFoundError):
    """Raised when a learning path references an unknown competence."""


class LearningPathNotFoundError(OLINotFoundError):
    """Raised when a learning path does not exist."""


class LearningProgressNotFoundError(OLINotFoundError):
    """Raised when a progress record does not exist."""


class LearningProgressTransitionNotAllowedError(OLIConflictError):
    """Raised when a requested progress transition is invalid."""
