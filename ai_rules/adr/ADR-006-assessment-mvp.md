# ADR-006 - Assessment MVP con evaluacion manual inicial

## Estado

Aprobado

## Fecha

2026-06-01

## Contexto

OLI ya cuenta con Identity y Learning inicial. El progreso Learning puede actualizarse con evidencia minima, pero aun no existe un dominio Assessment que permita registrar ejercicios, respuestas y resultados de evaluacion. Para avanzar el MVP sin sobreingenieria, se requiere una primera API Assessment alineada con el modelo de dominio oficial.

## Decision

Se implementara un Assessment MVP con evaluacion manual inicial compuesto por:

* `Exercise` asociado a una competencia Learning.
* `StudentAnswer` asociada a usuario y ejercicio.
* `EvaluationResult` asociado a una respuesta.

El slice no incorporara IA, eventos asincronos ni actualizacion automatica de `LearningProgress`. La integracion formal Assessment -> Learning Progress se diferira hasta tener reglas pedagogicas y contrato explicito.

## Alternativas consideradas

### Integrar IA desde el primer slice

Rechazada por sobreingenieria para Pre-MVP y por introducir dependencia externa antes de tener contratos internos estables.

### Actualizar Learning Progress directamente al evaluar

Rechazada para evitar acoplamiento prematuro entre Assessment y Learning. Assessment registra resultado; Learning conserva sus reglas de progreso.

### Crear solo endpoints simulados sin persistencia

Rechazada porque no aporta trazabilidad real ni avance de producto ejecutable.

## Consecuencias

Positivas:

* Avanza el dominio Assessment con persistencia real.
* Refuerza el flujo pedagogico ejercicio -> respuesta -> evaluacion -> feedback.
* Mantiene separacion de responsabilidades.
* Prepara una futura integracion con IA sin bloquear el MVP.

Negativas:

* La evaluacion es manual y no adaptativa en este slice.
* Aun no existe integracion automatica con progreso Learning.
* Los endpoints siguen pendientes de autorizacion real.

## Impacto arquitectonico

* Dominio afectado: Assessment Domain.
* Bounded context afectado: Assessment.
* Integracion secundaria: Learning Domain mediante `REF_LEARNING_COMPETENCE`.
* Base de datos: `LIN_ASSESSMENT_EXERCISE`, `LIN_ASSESSMENT_STUDENT_ANSWER`, `LIN_ASSESSMENT_EVALUATION_RESULT`.
* No modifica el estilo arquitectonico oficial.

## Revision futura

Revisar cuando se implemente evaluacion con IA y cuando Assessment deba emitir evidencia formal para actualizar Learning Progress.
