-- Snapshot documental Performance Indexes.
-- Fuente ejecutable: backend/alembic/versions/59502eb39b7b_add_composite_indexes_for_performance.py

-- Composite index para consultas de respuestas por usuario y ejercicio en Assessment.
CREATE INDEX ix_lin_assessment_student_answer_user_exercise ON "LIN_ASSESSMENT_STUDENT_ANSWER" (user_id, exercise_id);

-- Composite index para consultas de progreso por usuario y competencia en Learning.
CREATE INDEX ix_lin_learning_progress_user_competence ON "LIN_LEARNING_PROGRESS" (user_id, competence_id);

-- Composite index para consultas de progreso por usuario y estado en Learning.
CREATE INDEX ix_lin_learning_progress_user_status ON "LIN_LEARNING_PROGRESS" (user_id, status);
