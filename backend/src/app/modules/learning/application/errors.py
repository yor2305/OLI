class CompetenceCodeAlreadyExistsError(ValueError):
    """Raised when a competence code is already registered."""


class CompetenceNotFoundError(ValueError):
    """Raised when a learning path references an unknown competence."""


class LearningProgressNotFoundError(ValueError):
    """Raised when a progress record does not exist."""


class LearningProgressTransitionNotAllowedError(ValueError):
    """Raised when a requested progress transition is invalid."""
