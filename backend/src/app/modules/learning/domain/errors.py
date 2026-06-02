class DuplicateCompetenceCodeError(ValueError):
    """Raised when a competence code already exists."""


class InvalidLearningProgressTransitionError(ValueError):
    """Raised when a progress status transition is not allowed."""
