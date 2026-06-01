# Changelog

Todos los cambios relevantes de OLI se registraran en este archivo.

## 2026-06-01

### Added

* Primer slice backend del dominio Learning con catálogo de competencias.
* Endpoints `POST /api/v1/learning/competences` y `GET /api/v1/learning/competences`.
* Migración Alembic y snapshot SQL para `REF_LEARNING_COMPETENCE`.
* Diccionario de datos inicial del dominio Learning.
* Pruebas unitarias y API para creación/listado de competencias.
* Segundo slice backend del dominio Learning con rutas de aprendizaje y progreso inicial.
* Endpoints `POST /api/v1/learning/paths`, `GET /api/v1/learning/users/{user_id}/paths` y `GET /api/v1/learning/paths/{path_id}/progress`.
* Migración Alembic y snapshot SQL para `LIN_LEARNING_PATH`, `LIN_LEARNING_PATH_COMPETENCE` y `LIN_LEARNING_PROGRESS`.

## 2026-05-31

### Added

* Base documental y operativa inicial de OLI.
* Configuracion de OpenCode alineada con `ai_rules/`.
* `AGENTS.md` y `README.md` iniciales.
* Bootstrap inicial de estructura para backend, frontend, database, infrastructure, testing y observability.
* Base técnica inicial de backend con FastAPI y endpoint `/api/v1/health`.
* Base técnica inicial de frontend con React y Vite.
* Base técnica inicial de database para el dominio Identity.
* Integración inicial de SQLAlchemy y Alembic en backend.
* Primer contrato técnico del dominio Identity: catálogo de roles.
* Verificación mínima completada con `pytest`, build de frontend y validación offline de Alembic.
* ADR inicial para Docker Compose de desarrollo local.
* `docker-compose.yml` mínimo para `postgres`, `backend` y `frontend`.

### Changed

* Actualizado `ai_rules/context_engine/07_PROJECT_STATE.md` con el estado operativo real.
