# Diccionario de datos - Assessment Domain

## Proposito

El dominio Assessment gestiona ejercicios, respuestas de estudiantes y resultados de evaluacion. Este slice MVP habilita evaluacion manual inicial sin incorporar IA ni actualizar directamente progreso Learning.

## LIN_ASSESSMENT_EXERCISE

Tabla operativa de ejercicios asociados a competencias Learning.

| Campo | Tipo | Descripcion |
| --- | --- | --- |
| id | UUID | Identificador unico del ejercicio. |
| competence_id | UUID | Competencia asociada en `REF_LEARNING_COMPETENCE`. |
| title | VARCHAR(150) | Titulo del ejercicio. |
| instructions | TEXT | Instrucciones del ejercicio. |
| exercise_type | VARCHAR(30) | CONCEPTUAL, PRACTICAL, CODE, CASE_STUDY. |
| difficulty | VARCHAR(30) | BASIC, INTERMEDIATE, ADVANCED. |
| status | VARCHAR(30) | ACTIVE o ARCHIVED. |
| created_at | TIMESTAMPTZ | Fecha de creacion. |
| updated_at | TIMESTAMPTZ | Fecha de actualizacion. |

## LIN_ASSESSMENT_STUDENT_ANSWER

Tabla operativa de respuestas entregadas por estudiantes.

| Campo | Tipo | Descripcion |
| --- | --- | --- |
| id | UUID | Identificador unico de la respuesta. |
| exercise_id | UUID | Ejercicio respondido. |
| user_id | UUID | Usuario estudiante que responde. |
| answer_text | TEXT | Respuesta textual del estudiante. |
| status | VARCHAR(30) | SUBMITTED o EVALUATED. |
| submitted_at | TIMESTAMPTZ | Fecha de envio. |
| updated_at | TIMESTAMPTZ | Fecha de actualizacion. |

## LIN_ASSESSMENT_EVALUATION_RESULT

Tabla operativa de resultados de evaluacion manual inicial.

| Campo | Tipo | Descripcion |
| --- | --- | --- |
| id | UUID | Identificador unico del resultado. |
| answer_id | UUID | Respuesta evaluada. Un resultado por respuesta. |
| score | INTEGER | Puntaje entre 0 y 100. |
| level | VARCHAR(30) | NEEDS_REINFORCEMENT, IN_PROGRESS, MASTERED. |
| feedback_summary | VARCHAR(500) | Retroalimentacion pedagogica breve. |
| evaluated_at | TIMESTAMPTZ | Fecha de evaluacion. |

## Trazabilidad

```text
PNL_ASSESSMENT_RESULT
↓
POST /api/v1/assessment/evaluations
↓
EvaluateStudentAnswerUseCase
↓
EvaluationResult
↓
LIN_ASSESSMENT_EVALUATION_RESULT
```

## Reglas

* Assessment referencia competencias Learning, no las duplica.
* Assessment no modifica directamente `LIN_LEARNING_PROGRESS` en este slice.
* La evaluacion manual no reemplaza una futura evaluacion asistida por IA.
* Cada respuesta solo puede tener un resultado de evaluacion.
