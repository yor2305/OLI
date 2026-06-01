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
