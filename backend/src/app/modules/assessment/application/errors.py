class AssessmentApplicationError(Exception):
    pass


class AssessmentCompetenceNotFoundError(AssessmentApplicationError):
    pass


class ExerciseNotFoundError(AssessmentApplicationError):
    pass


class StudentAnswerNotFoundError(AssessmentApplicationError):
    pass


class EvaluationResultAlreadyExistsError(AssessmentApplicationError):
    pass


class EvaluationScoreInvalidError(AssessmentApplicationError):
    pass
