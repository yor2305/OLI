-- Snapshot documental Assessment MVP.
-- Fuente ejecutable: backend/alembic/versions/20260601_0007_assessment_mvp.py

CREATE TABLE "LIN_ASSESSMENT_EXERCISE" (
    id UUID PRIMARY KEY,
    competence_id UUID NOT NULL REFERENCES "REF_LEARNING_COMPETENCE"(id),
    title VARCHAR(150) NOT NULL,
    instructions TEXT NOT NULL,
    exercise_type VARCHAR(30) NOT NULL,
    difficulty VARCHAR(30) NOT NULL,
    status VARCHAR(30) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_lin_assessment_exercise_type CHECK (exercise_type IN ('CONCEPTUAL', 'PRACTICAL', 'CODE', 'CASE_STUDY')),
    CONSTRAINT ck_lin_assessment_exercise_difficulty CHECK (difficulty IN ('BASIC', 'INTERMEDIATE', 'ADVANCED')),
    CONSTRAINT ck_lin_assessment_exercise_status CHECK (status IN ('ACTIVE', 'ARCHIVED'))
);

CREATE INDEX ix_lin_assessment_exercise_competence_id ON "LIN_ASSESSMENT_EXERCISE" (competence_id);
CREATE INDEX ix_lin_assessment_exercise_status ON "LIN_ASSESSMENT_EXERCISE" (status);

CREATE TABLE "LIN_ASSESSMENT_STUDENT_ANSWER" (
    id UUID PRIMARY KEY,
    exercise_id UUID NOT NULL REFERENCES "LIN_ASSESSMENT_EXERCISE"(id),
    user_id UUID NOT NULL REFERENCES "LIN_IDENTITY_USER"(id),
    answer_text TEXT NOT NULL,
    status VARCHAR(30) NOT NULL,
    submitted_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_lin_assessment_student_answer_status CHECK (status IN ('SUBMITTED', 'EVALUATED'))
);

CREATE INDEX ix_lin_assessment_student_answer_exercise_id ON "LIN_ASSESSMENT_STUDENT_ANSWER" (exercise_id);
CREATE INDEX ix_lin_assessment_student_answer_user_id ON "LIN_ASSESSMENT_STUDENT_ANSWER" (user_id);
CREATE INDEX ix_lin_assessment_student_answer_status ON "LIN_ASSESSMENT_STUDENT_ANSWER" (status);

CREATE TABLE "LIN_ASSESSMENT_EVALUATION_RESULT" (
    id UUID PRIMARY KEY,
    answer_id UUID NOT NULL UNIQUE REFERENCES "LIN_ASSESSMENT_STUDENT_ANSWER"(id),
    score INTEGER NOT NULL,
    level VARCHAR(30) NOT NULL,
    feedback_summary VARCHAR(500) NOT NULL,
    evaluated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT ck_lin_assessment_evaluation_result_score CHECK (score >= 0 AND score <= 100),
    CONSTRAINT ck_lin_assessment_evaluation_result_level CHECK (level IN ('NEEDS_REINFORCEMENT', 'IN_PROGRESS', 'MASTERED'))
);

CREATE INDEX ix_lin_assessment_evaluation_result_answer_id ON "LIN_ASSESSMENT_EVALUATION_RESULT" (answer_id);
CREATE INDEX ix_lin_assessment_evaluation_result_level ON "LIN_ASSESSMENT_EVALUATION_RESULT" (level);
