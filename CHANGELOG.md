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
* Tercer slice backend del dominio Learning con actualización de progreso basada en evidencia mínima.
* Endpoint `PATCH /api/v1/learning/progress/{progress_id}`.
* ADR-003 para evidencia mínima y transiciones de progreso.
* Migración Alembic, snapshot SQL y diccionario de datos para `HIS_LEARNING_PROGRESS_EVIDENCE`.
* Blueprint arquitectonico oficial en `docs/architecture/OLI_OFFICIAL_BLUEPRINT.md`.
* ADR-004 para adoptar el blueprint como guia oficial de crecimiento modular de OLI.
* Export documental listo para Notion en `docs/notion/OLI_NOTION_PROJECT_EXPORT.md`.
* Proyecto OLI publicado en Notion: https://www.notion.so/3735a3b4a7ba81a4a23bd552ea988e33
* Blueprint oficial publicado en Notion: https://www.notion.so/3735a3b4a7ba812397c1debb4a1a4cd0
* Documentos de Notion corregidos a idioma español y export local sincronizado.
* Frontend Learning inicial con `PNL_LEARNING_PROGRESS` para seleccionar usuario, crear rutas con competencias existentes, consultar progreso por ruta y actualizar progreso con evidencia manual.
* ADR-005 para la integración frontend del flujo de progreso Learning sin duplicar reglas de transición del backend.
* Comando OpenCode `/mejorarprompts` registrado en `opencode.jsonc` para convertir solicitudes vagas en prompts profesionales.
* Auditoría de diseño web y prompt Stitch documentados en `docs/design/OLI_WEB_DESIGN_AUDIT_AND_STITCH_PROMPT.md`.
* Dashboard principal `PNL_DASHBOARD_STUDENT` implementado en React con navegación, métricas, ruta activa, agentes, progreso, recomendaciones y feedback pedagógico.
* Configuración Stitch MCP corregida para usar OAuth access token generado por wrapper local en lugar de API key placeholder.
* Assessment MVP backend con ejercicios, respuestas de estudiante y resultados de evaluación manual.
* Endpoints `POST /api/v1/assessment/exercises`, `GET /api/v1/assessment/exercises`, `POST /api/v1/assessment/answers`, `GET /api/v1/assessment/users/{user_id}/answers`, `POST /api/v1/assessment/evaluations` y `GET /api/v1/assessment/answers/{answer_id}/evaluation`.
* ADR-006 para Assessment MVP con evaluación manual inicial.
* Migración Alembic, snapshot SQL y diccionario de datos para Assessment Domain.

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

## 2026-06-02

### Added

* `backend/src/app/core/seed.py`: seed de datos usando modelos ORM (roles, usuarios, competencias) en el lifespan de FastAPI.

### Changed

* `backend/docker-entrypoint.sh`: removida llamada a `bootstrap.py`; seed ahora corre en el startup de la app.
* `backend/src/app/main.py`: lifespan con seed via `SessionLocal` + manejo de errores silencioso.

### Fixed

* Incompatibilidad de quoting en PostgreSQL: tablas con mayúsculas (`"REF_IDENTITY_ROLE"`) no se encontraban con raw SQL sin quoting. Seed migrado a modelos ORM que manejan quoting correctamente.

## 2026-06-02 (v2)

### Added

* `frontend/src/modules/admin/components/UsersPanel.jsx`, `CreateExercisePanel.jsx`, `EvaluateAnswersPanel.jsx`: paneles extraídos de AdminDashboard.
* `frontend/src/shared/components/UserBadge.jsx`: componente reutilizable con nombre, rol y botón de logout.
* `backend/src/app/modules/identity/presentation/routes.py`: endpoint `GET /identity/users/me` para obtener perfil del usuario autenticado.

### Changed

* `frontend/src/shared/auth/AuthContext.jsx`: ahora persiste perfil de usuario (`user`), cierra sesión en backend al hacer logout, refresca perfil al cargar página.
* `frontend/src/app/App.jsx`: añadido spinner de carga durante verificación de sesión.
* `frontend/src/modules/learning/components/student/StudentSidebar.jsx`: integrado `UserBadge` al final del sidebar.
* `frontend/src/modules/admin/pages/AdminDashboard.jsx`: reemplazado logout inline por `UserBadge`; simplificados imports.
* `frontend/src/styles/index.css`: añadidas clases `.user-badge`, `.user-badge-info`, `.user-badge-role`, `.user-badge-logout`.
