from app.shared.errors import OLIApplicationError, OLIConflictError, OLINotFoundError, OLIValidationError


class AssessmentApplicationError(OLIApplicationError):
    pass


class AssessmentCompetenceNotFoundError(OLINotFoundError):
    pass


class ExerciseNotFoundError(OLINotFoundError):
    pass


class StudentAnswerNotFoundError(OLINotFoundError):
    pass


class EvaluationResultAlreadyExistsError(OLIConflictError):
    pass


class EvaluationScoreInvalidError(OLIValidationError):
    pass
