# ADR-014 - Recomendacion de siguiente paso desde progreso Learning existente

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

OLI necesita guiar al estudiante con un siguiente paso accionable despues del diagnostico. El modelo de dominio define que el aprendizaje debe iniciar con diagnostico, continuar con ruta, practica, evidencia, evaluacion y recomendacion.

Ya existen datos suficientes en Learning para derivar una recomendacion inicial sin crear nuevas tablas:

* `LIN_LEARNING_PATH`
* `LIN_LEARNING_PROGRESS`
* `REF_LEARNING_COMPETENCE`

Crear una tabla o motor separado de recomendaciones en esta etapa incrementaria complejidad antes del MVP.

## Decision

Implementar la recomendacion de siguiente paso como un caso de uso de lectura en el bounded context Learning:

```text
Usuario
↓
Learning Progress + Learning Path + Competence
↓
GetLearningNextStepRecommendationUseCase
↓
LearningNextStepRecommendationDTO
↓
GET /api/v1/learning/users/{user_id}/next-step-recommendation
```

La recomendacion se deriva con reglas simples:

1. Si no hay ruta, recomendar crear ruta inicial.
2. Si hay ruta sin progreso, recomendar iniciar practica.
3. Si existe progreso en refuerzo, priorizar refuerzo.
4. Si existe progreso iniciado, recomendar continuar practica.
5. Si existe progreso no iniciado, recomendar iniciar esa competencia.
6. Si todo esta dominado, recomendar evaluacion avanzada o una ruta de mayor dificultad.

## Alternativas evaluadas

### Tabla de recomendaciones persistidas

Ventaja: permite historico especifico de recomendaciones.

Desventaja: introduce persistencia prematura y requiere reglas de expiracion, auditoria y sincronizacion.

Decision: descartada para MVP.

### Motor Strategy para multiples algoritmos

Ventaja: extensible para IA o reglas avanzadas.

Desventaja: patron prematuro sin variabilidad real actual.

Decision: descartada por ahora. Podra incorporarse cuando existan algoritmos intercambiables.

### Calculo local en frontend

Ventaja: rapido de implementar.

Desventaja: duplica reglas de aprendizaje, genera drift y acopla la experiencia visual a logica de dominio.

Decision: descartada.

## Consecuencias

* Learning mantiene la regla de recomendacion en Application Layer.
* El frontend consume una recomendacion oficial y deja de duplicar diagnostico central.
* No se crean tablas nuevas.
* No se agrega acoplamiento entre bounded contexts.
* La decision es compatible con evolucion futura hacia Strategy o IA si aparece necesidad real.

## Riesgos

* La recomendacion inicial es heuristica y no adaptativa avanzada.
* El orden de prioridad depende del estado de progreso disponible.
* Se requiere continuar mejorando con detalles de ruta ordenada y evidencia historica.

## Quality Gates

* Gate 2 Dominio: PASS, pertenece a Learning Domain.
* Gate 3 Arquitectura: PASS, respeta Clean Architecture.
* Gate 4 Simplicidad: PASS, evita tabla o motor prematuro.
* Gate 7 Drift Control: PASS, evita duplicacion de reglas en frontend.
