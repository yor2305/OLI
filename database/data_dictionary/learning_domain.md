# Learning Domain Data Dictionary

## REF_LEARNING_COMPETENCE

Tabla de referencia para competencias de aprendizaje.

Propósito:

* Registrar competencias medibles del dominio Learning.
* Servir como base para diagnósticos, rutas de aprendizaje, ejercicios y progreso futuro.

Campos principales:

* `id`: identificador UUID de la competencia.
* `code`: código único funcional de la competencia.
* `name`: nombre visible de la competencia.
* `description`: descripción funcional y pedagógica.
* `domain`: área de conocimiento asociada (por ejemplo, PROGRAMMING, SECURITY, CLOUD).
* `level`: nivel de dificultad controlado (`BASIC`, `INTERMEDIATE`, `ADVANCED`).
* `is_active`: indicador de disponibilidad para uso funcional.
* `created_at`: fecha de creación del registro.
* `updated_at`: fecha de última actualización.

Índices principales:

* `code` — índice único para evitar duplicados funcionales.
* `domain` — filtro por dominio de conocimiento.
* `is_active` — filtro para catálogo activo.

## LIN_LEARNING_PATH

Tabla operativa para rutas de aprendizaje personalizadas por usuario.

Campos principales:

* `id`: identificador UUID de la ruta.
* `user_id`: relación con `LIN_IDENTITY_USER`.
* `title`: título visible de la ruta.
* `objective`: objetivo pedagógico de la ruta.
* `status`: estado controlado (`ACTIVE`, `COMPLETED`, `PAUSED`).
* `created_at`: fecha de creación del registro.
* `updated_at`: fecha de última actualización.

Índices principales:

* `user_id`
* `status`

## LIN_LEARNING_PATH_COMPETENCE

Tabla operativa de relación ordenada entre rutas de aprendizaje y competencias.

Campos principales:

* `id`: identificador UUID de la relación.
* `path_id`: relación con `LIN_LEARNING_PATH`.
* `competence_id`: relación con `REF_LEARNING_COMPETENCE`.
* `sequence_order`: orden pedagógico dentro de la ruta.
* `created_at`: fecha de creación del registro.

Restricciones principales:

* Una competencia no puede repetirse dentro de la misma ruta.
* Un mismo orden no puede repetirse dentro de la misma ruta.

## LIN_LEARNING_PROGRESS

Tabla operativa para progreso del estudiante por ruta y competencia.

Campos principales:

* `id`: identificador UUID del progreso.
* `user_id`: relación con `LIN_IDENTITY_USER`.
* `path_id`: relación con `LIN_LEARNING_PATH`.
* `competence_id`: relación con `REF_LEARNING_COMPETENCE`.
* `status`: estado controlado (`NOT_STARTED`, `IN_PROGRESS`, `IN_REINFORCEMENT`, `MASTERED`).
* `evidence_count`: cantidad de evidencias asociadas al avance.
* `created_at`: fecha de creación del registro.
* `updated_at`: fecha de última actualización.

Índices principales:

* `user_id`
* `path_id`
* `status`

## HIS_LEARNING_PROGRESS_EVIDENCE

Tabla historica para evidencias minimas de avance asociadas al progreso de aprendizaje.

Proposito:

* Registrar cada actualizacion de progreso con estado anterior, estado nuevo y evidencia declarada.
* Mantener trazabilidad pedagogica sin mezclar historico dentro de la tabla operativa `LIN_LEARNING_PROGRESS`.
* Preparar integracion futura con Assessment sin acoplamiento prematuro.

Campos principales:

* `id`: identificador UUID de la evidencia.
* `progress_id`: relacion con `LIN_LEARNING_PROGRESS`.
* `previous_status`: estado anterior del progreso.
* `new_status`: nuevo estado del progreso.
* `evidence_type`: clasificacion minima de la evidencia, por ejemplo `MANUAL`, `EXERCISE`, `ASSESSMENT`.
* `evidence_summary`: descripcion breve de la evidencia que justifica el cambio.
* `created_at`: fecha de registro de la evidencia.

Indices principales:

* `progress_id`
* `created_at`

## Diagrama conceptual de relaciones

```text
LIN_IDENTITY_USER
    |
    | 1:N
    v
LIN_LEARNING_PATH
    |
    | 1:N
    v
LIN_LEARNING_PATH_COMPETENCE ---- N:1 ---- REF_LEARNING_COMPETENCE
    |
    | deriva progreso inicial
    v
LIN_LEARNING_PROGRESS ---- 1:N ---- HIS_LEARNING_PROGRESS_EVIDENCE
```

## Evaluacion de estructura actual

Fortalezas:

* Las tablas respetan convenciones oficiales: `REF_`, `LIN_` y `HIS_`.
* `REF_LEARNING_COMPETENCE` separa catalogo de competencias de datos operativos.
* `LIN_LEARNING_PATH_COMPETENCE` preserva orden pedagogico y evita duplicados por ruta.
* `LIN_LEARNING_PROGRESS` mantiene el estado operativo actual por ruta y competencia.
* `HIS_LEARNING_PROGRESS_EVIDENCE` mantiene historial sin sobrecargar la tabla operativa.

Mejoras futuras recomendadas:

* Evaluar tablas `PAR_` cuando existan parametros administrables reales, por ejemplo tipos de evidencia o politicas de transicion configurables.
* Evaluar indices compuestos cuando existan consultas reales por `user_id`, `path_id` y `status` con volumen significativo.
* Vincular evidencias con Assessment cuando existan evaluaciones, respuestas y resultados formales.
