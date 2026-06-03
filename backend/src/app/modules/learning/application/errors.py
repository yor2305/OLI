from app.shared.errors import OLIAuthorizationError, OLIConflictError, OLINotFoundError


class CompetenceCodeAlreadyExistsError(OLIConflictError):
    """Raised when a competence code is already registered."""


class LearningProgressForbiddenError(OLIAuthorizationError):
    """Raised when a user attempts to update progress they do not own."""


class CompetenceNotFoundError(OLINotFoundError):
    """Raised when a learning path references an unknown competence."""


class LearningPathNotFoundError(OLINotFoundError):
    """Raised when a learning path does not exist."""


class LearningProgressNotFoundError(OLINotFoundError):
    """Raised when a progress record does not exist."""


class LearningProgressTransitionNotAllowedError(OLIConflictError):
    """Raised when a requested progress transition is invalid."""
