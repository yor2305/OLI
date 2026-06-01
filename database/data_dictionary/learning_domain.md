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
