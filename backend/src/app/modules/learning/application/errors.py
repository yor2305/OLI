class CompetenceCodeAlreadyExistsError(ValueError):
    """Raised when a competence code is already registered."""


class CompetenceNotFoundError(ValueError):
    """Raised when a learning path references an unknown competence."""
