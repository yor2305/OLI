# Changelog

Todos los cambios relevantes de OLI se registraran en este archivo.

## 2026-06-02

### Added

* Auditoría arquitectónica integral en `docs/architecture/OLI_ARCHITECTURE_REVIEW_2026-06-02.md` con plan de 2 días por bloques.
* ADR-016 (CheckConstraint naming `ck_`), ADR-017 (ownership compartido), ADR-018 (handler global de errores), ADR-019 (code splitting por ruta).
* Rate limiting con `slowapi` en login/registro y `backend/src/app/shared/rate_limit.py`.
* Handler global de `OLIApplicationError` con mapeo HTTP y campo `code` estable para clientes/observabilidad.
* Endpoint `GET /api/v1/assessment/exercises/{exercise_id}` con caso de uso `GetExerciseUseCase`.
* Infraestructura de pruebas frontend con Vitest + Testing Library (`ErrorBoundary`, `LoadingScreen`, cliente API): 8 tests.
* `ErrorBoundary` global y `LoadingScreen` reutilizable en frontend.
* Code splitting por ruta (`React.lazy` + `Suspense`) y `React.StrictMode`.
* Migración Alembic `20260602_0008` (índice `competence_id` y columna de auditoría).

### Changed

* Registro público restringido: solo crea usuarios con rol `STUDENT`; roles privilegiados requieren autorización.
* Ownership checks centralizados (`ensure_owner_or_role`) en Identity, Learning y Assessment.
* CORS restrictivo por métodos/headers configurables.
* N+1 resuelto en detalle de ruta Learning con `find_by_ids` (batch lookup).
* `frontend/getExerciseById` consume el endpoint real en vez de filtrar client-side.
* `React.memo` en `MetricCard` y `AgentSelectionPanel`; `AbortController` con timeout en el cliente API.
* Errores silenciosos del frontend ahora registran en consola y/o muestran estado controlado.
* Eliminado dead code frontend (~638 líneas) y `backdrop-filter` para reducir overhead de render.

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

## 2026-06-02 (v3)

### Added

* ADR-008 a ADR-013 para TailwindCSS v4, contratos compartidos, Repository Protocol, routing frontend, errores compartidos y consolidacion de servicios API.
* `backend/src/app/shared/errors.py`: jerarquia comun de errores de aplicacion.
* `backend/src/app/shared/contracts/learning.py`: contrato compartido para sincronizar progreso desde Assessment sin acoplamiento directo.
* `backend/src/app/modules/learning/application/services/progress_sync.py`: adaptador de Learning para sincronizacion de progreso.
* `frontend/src/routes/AppRouter.jsx`: rutas `/login`, `/student`, `/admin` con guardas de autenticacion y rol.
* `backend/tests/__init__.py`: paquete de tests importable en entornos Python recientes.
* Documentacion de seeds y snapshots documentales para usuarios y competencias.

### Changed

* Assessment usa `typing.Protocol` en repositorios de dominio, alineado con Identity y Learning.
* Assessment depende de `LearningProgressSyncPort` en lugar de importar casos de uso/repositorios internos de Learning.
* `AuthContext` carga `role_code` resolviendo el rol del usuario desde el catalogo real.
* Frontend centraliza operaciones de Identity en `identityApi.js`; `authApi.js` queda como re-export temporal.
* Vite integra `@tailwindcss/vite` y `index.css` importa TailwindCSS v4.

### Verified

* Backend: `pytest` -> 55 passed.
* Frontend: `npm run build` -> build exitoso.

## 2026-06-02 (v4)

### Added

* Hook `useStudentDashboardData` para centralizar carga de datos reales del dashboard estudiante.
* Componentes `NextStepPanel` y `DiagnosticPanel` para guiar el flujo pedagogico con menor carga cognitiva.

### Changed

* `PNL_DASHBOARD_STUDENT` redisenado como experiencia educativa guiada: proximo paso, estado de aprendizaje, metricas, ruta activa, agentes, progreso, recomendaciones y evaluacion.
* `StudentHero`, `StudentSidebar`, `ProgressOverviewPanel`, `FeedbackPanel` y `AssessmentPanel` ajustados para navegacion clara, feedback visual y accesibilidad basica.
* Estilos globales actualizados con paleta clara elegante: azul profundo, slate, lavanda suave, menta y cyan controlado.

### Verified

* Frontend: `npm run build` -> build exitoso.

### Notes

* Stitch MCP fue invocado para generar referencia visual, pero respondio 401 por falta de token OAuth2 valido en el proceso actual. La implementacion se realizo usando el prompt oficial documentado en `docs/design/OLI_WEB_DESIGN_AUDIT_AND_STITCH_PROMPT.md` como especificacion de diseno.

## 2026-06-02 (v5)

### Fixed

* `.opencode/scripts/stitch-proxy.ps1`: ahora elimina cualquier `STITCH_API_KEY` heredada antes de exportar `STITCH_ACCESS_TOKEN`, evitando que el SDK de Stitch prefiera API key sobre OAuth.

### Added

* `.opencode/scripts/stitch-doctor.ps1`: diagnostico reproducible de Stitch MCP con OAuth.
* `docs/operations/STITCH_MCP_OPENCODE.md`: guia operativa para validar Stitch MCP en OpenCode.
* `opencode.jsonc`: timeout de Stitch MCP ampliado a 180000 ms.

### Verified

* `stitch-doctor.ps1` reporto `Stitch API: Healthy (200)`, `All checks passed!` y salida controlada `exit_code=0`.
* El CLI de Stitch pudo listar herramientas MCP usando OAuth y sin API key.

## 2026-06-02 (v6)

### Added

* Proyecto Stitch `OLI Web App UX Redesign` con referencias desktop y mobile para `PNL_DASHBOARD_STUDENT` usando el sistema visual `Adaptive Engineering Intelligence`.
* Bloque `auth-helper` en login para explicar el flujo OLI: diagnostico, ruta, practica y progreso.
* Bloque `knowledge-strip` en el panel de agentes para representar conocimiento especializado sin simular capacidades no implementadas.

### Changed

* `PNL_DASHBOARD_STUDENT`: navegación ajustada a Inicio, Agentes, Rutas, Progreso, Ejercicios, Evaluacion y Conocimiento; copy del hero simplificado; feedback separado del ancla de evaluación para evitar `id` duplicado.
* `frontend/src/styles/index.css`: aplicada traducción visual de Stitch con paleta clara, azul profundo, slate, cyan controlado, menta suave, tarjetas por capas, foco accesible, navegación mobile fija y estilos light para login/admin.
* `AdminDashboard`: reemplazado layout inline del header por clase reutilizable `admin-hero-layout`.
* `UserBadge`: boton de salida tipado como `type="button"`.

### Verified

* Frontend: `npm run build` -> build exitoso.

## 2026-06-02 (v7)

### Added

* `docs/architecture/OLI_BACKEND_MVP_EXECUTION_PLAN.md`: plan profesional de ejecucion backend MVP por fases y vertical slices.
* `GET /api/v1/learning/users/{user_id}/diagnostic-summary`: endpoint protegido para diagnostico resumido de aprendizaje por estudiante.
* `GetLearningDiagnosticSummaryUseCase`: caso de uso que deriva estado diagnostico desde rutas, progreso y evidencias existentes.
* `LearningDiagnosticSummaryDTO` y `LearningDiagnosticSummaryResponse`.
* `LearningDiagnosticLevel`: niveles `NO_ROUTE`, `READY_TO_START`, `ACTIVE`, `NEEDS_REINFORCEMENT` y `MASTERING`.

### Changed

* `LearningProgressRepository`: agregado `list_by_user` para consultar progreso por estudiante sin mezclar logica en routers.
* Autorizacion de Learning reforzada: el diagnostico solo puede verlo el estudiante dueño o roles `ADMIN`/`TEACHER`.

### Verified

* Backend: `pytest` -> 60 passed.

## 2026-06-02 (v8)

### Added

* `GET /api/v1/learning/users/{user_id}/next-step-recommendation`: endpoint protegido para recomendacion accionable de siguiente paso.
* `GetLearningNextStepRecommendationUseCase`: caso de uso de lectura que deriva la recomendacion desde rutas, progreso y competencias existentes.
* `LearningNextStepRecommendationDTO` y `LearningNextStepRecommendationResponse`.
* Enums de dominio `LearningRecommendationAction` y `LearningRecommendationPriority`.
* `ADR-014`: decision de derivar la recomendacion desde progreso Learning existente sin tabla nueva ni motor prematuro.
* Pruebas unitarias y API para recomendacion de siguiente paso.

### Changed

* `PNL_DASHBOARD_STUDENT` ahora consume diagnostico y recomendacion reales desde backend.
* `useStudentDashboardData` elimina la carga inicial de `GET /identity/users` para estudiantes y usa el usuario autenticado desde `AuthContext`.
* `DiagnosticPanel` muestra `LearningDiagnosticSummary` oficial.
* `NextStepPanel` muestra recomendacion oficial, prioridad y razonamiento.

### Verified

* Backend: `pytest` -> 65 passed.
* Frontend: `npm run build` -> build exitoso.

## 2026-06-02 (v9)

### Added

* `GET /api/v1/learning/paths/{path_id}/details`: endpoint protegido para detalle de ruta con competencias ordenadas y progreso asociado.
* `GetLearningPathDetailsUseCase`: read model de aplicacion para componer ruta, competencias y progreso dentro del bounded context Learning.
* `LearningPathDetailsDTO`, `LearningPathCompetenceProgressDTO` y schemas de respuesta asociados.
* `ADR-015`: decision de exponer detalle de ruta como read model sin nueva tabla materializada.
* Pruebas unitarias y API para detalle de ruta, orden de competencias y autorizacion.

### Changed

* `LearningPathRepository`: agregado `find_by_id` y `list_competences_by_path`.
* `PNL_DASHBOARD_STUDENT`: ahora usa detalle de ruta para progreso ordenado en lugar de derivar nombres desde catalogo global.
* `ProgressOverviewPanel`: usa `competence_name` del detalle oficial cuando esta disponible.

### Verified

* Backend: `pytest` -> 69 passed.
* Frontend: `npm run build` -> build exitoso.
