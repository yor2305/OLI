# OpenCode Learning Intelligence (OLI)

# 07_PROJECT_STATE.md

## Estado Oficial del Proyecto

**Versión:** 2.1

**Estado:** Activo

**Clasificación:** Fuente Oficial de Estado y Continuidad

**Última Actualización:** 2026-06-02

---

# 1. PROPÓSITO

Este documento representa la fuente oficial del estado actual del proyecto.

Su objetivo es permitir que OpenCode:

* Sepa exactamente dónde se encuentra el proyecto.
* Conozca qué se ha realizado.
* Conozca qué está en construcción.
* Conozca qué está pendiente.
* Conozca qué riesgos existen.
* Conozca cuál es el siguiente paso lógico.
* Mantenga continuidad entre sesiones.
* Evite repetir trabajo ya realizado.

Este documento tiene prioridad máxima dentro del sistema de navegación de OLI.

---

# 2. ESTADO GENERAL

## Proyecto

OpenCode Learning Intelligence (OLI)

---

## Estado Actual

FASE DE IMPLEMENTACIÓN INICIAL

---

## Nivel de Madurez

Pre-MVP

---

## Objetivo Actual

Construir la primera integración funcional del producto a partir del bootstrap técnico ya validado.

---

# 3. VISIÓN RESUMIDA

OLI es una plataforma de aprendizaje adaptativo basada en inteligencia artificial, agentes especializados y rutas de aprendizaje personalizadas.

Su objetivo es acompañar estudiantes universitarios en:

* Diagnóstico.
* Aprendizaje.
* Práctica.
* Evaluación.
* Seguimiento.

Principio central:

Diagnosticar antes de enseñar.

Enseñar antes de evaluar.

Evaluar antes de avanzar.

---

# 4. FASE ACTUAL

## Fase Principal

Implementación

---

## Subfase Actual

Implementación backend del Assessment MVP: ejercicios, respuestas de estudiante y evaluación manual inicial.

---

## Estado de la Subfase

COMPLETADO.

---

# 5. ARQUITECTURA OFICIAL

## Estilo Arquitectónico

Monolito Modular Evolutivo.

---

## Backend

FastAPI

Python

PostgreSQL

SQLAlchemy

Alembic

---

## Frontend

React

Vite

TailwindCSS

---

## Infraestructura

Docker

Docker Compose

Nginx

---

# 6. DOMINIOS IDENTIFICADOS

## Identity Domain

Gestión de usuarios, autenticación y perfiles.

---

## Learning Domain

Contenido educativo y rutas de aprendizaje.

---

## Assessment Domain

Evaluaciones, resultados y progreso.

---

## Agent Domain

Agentes inteligentes especializados.

---

## Knowledge Domain

Gestión de conocimiento y contexto.

---

## Analytics Domain

Métricas y seguimiento académico.

---

# 7. COMPONENTES COMPLETADOS

## Arquitectura Documental

Estado: COMPLETADO

Documentos operativos bajo `ai_rules/core/`:

* 00_PRODUCT_VISION.md
* 01_SYSTEM_OBJECTIVES.md
* 02_INVIOLABLE_RULES.md
* 03_AGENT_MASTER.md
* 04_ARCHITECTURE_OVERVIEW.md
* 05_DOMAIN_MODEL.md
* `docs/architecture/OLI_OFFICIAL_BLUEPRINT.md`

---

## Ingeniería IA

Estado: COMPLETADO

Documentos operativos:

* 01_AI_FIRST_PRINCIPLES.md
* 02_PROMPT_ENGINEERING.md

---

## Context Engine Base

Estado: COMPLETADO

Documentos operativos:

* 06_CONTEXT_ORCHESTRATOR.md
* 07_PROJECT_STATE.md

Pendientes relacionados:

* 08_MCP_REGISTRY.md
* 09_CONTEXT_ROUTES.md

---

## Engineering Quality Layer

Estado: COMPLETADO

Documentos operativos:

* 10_ENGINEERING_GUARDRAILS.md
* 11_DRIFT_CONTROL.md
* 12_PATTERN_DECISION_GUIDE.md
* 13_FAILURE_FIRST_DESIGN.md
* 14_QUALITY_GATES.md
* 15_SKILL_GOVERNANCE.md

---

## Skill Governance Base

Estado: COMPLETADO

Skills disponibles:

* oli-master
* oli-architect
* oli-backend
* oli-frontend
* oli-database
* oli-qa
* oli-auditor

---

## Capa Operativa de OpenCode

Estado: COMPLETADO

Elementos operativos:

* `opencode.jsonc`
* `AGENTS.md`
* Comando `/mejorarprompts` registrado para mejorar prompts desde OpenCode.

---

## Trazabilidad de Repositorio

Estado: COMPLETADO

Elementos operativos:

* Repositorio Git inicializado.
* Commits descriptivos de base documental.
* `README.md`
* `CHANGELOG.md`
* `.env.example`

---

## Bootstrap Técnico Inicial

Estado: COMPLETADO

Elementos operativos:

* `backend/pyproject.toml`
* `backend/src/app/main.py`
* Router base y endpoint `/api/v1/health`
* `frontend/package.json`
* `frontend/vite.config.js`
* `frontend/src/main.jsx`
* Integración frontend con `/api/v1/health`
* `database/schema/001_identity_base.sql`
* `database/seeds/001_identity_roles.sql`
* `database/data_dictionary/identity_domain.md`
* Configuración inicial de SQLAlchemy y Alembic
* Pruebas backend mínimas y build frontend validada

---

## Infraestructura Local Base

Estado: COMPLETADO

Elementos operativos:

* `docker-compose.yml`
* `backend/Dockerfile`
* `frontend/Dockerfile`
* `infrastructure/environments/local/postgres.env`
* `infrastructure/environments/local/backend.env`
* `infrastructure/environments/local/frontend.env`
* ADR para Docker Compose local de desarrollo
* Ejecución real validada de `postgres`, `backend` y `frontend`
* Migraciones Alembic ejecutadas sobre PostgreSQL real

---

# 8. COMPONENTES EN CONSTRUCCIÓN

## Normalización de Rutas Documentales

Estado: COMPLETADO

Observación:

* La estructura documental operativa ya fue consolidada bajo `ai_rules/`.
* `opencode.jsonc` y `AGENTS.md` fueron alineados con las rutas activas.

---

## Gobernanza MCP

Estado: PENDIENTE

Pendientes:

* 08_MCP_REGISTRY.md

---

## Context Routes

Estado: PENDIENTE

Pendientes:

* 09_CONTEXT_ROUTES.md

---

## Producto Ejecutable

Estado: COMPLETADO

Hitos alcanzados:

* Persistencia funcional del dominio Identity completa: roles, usuarios (con password hashing) y sesiones.
* API REST funcional: CRUD de usuarios, autenticación (login/logout), catálogo de roles.
* Frontend Identity conectado con datos reales del backend: registro, login, listado paginado, actualización de estado y sesiones activas.
* Backend Learning inicial: catálogo de competencias con endpoint de creación/listado, DTOs, validación Pydantic, repositorio SQLAlchemy, migración Alembic y diccionario de datos.
* Backend Learning Path inicial: creación/listado de rutas por usuario y consulta de progreso inicial por ruta, con persistencia relacional sobre competencias.
* Backend Learning Progress: actualización de progreso con evidencia mínima, control de transiciones en dominio, endpoint `PATCH /api/v1/learning/progress/{progress_id}`, tabla histórica `HIS_LEARNING_PROGRESS_EVIDENCE`, ADR-003, snapshot SQL, diccionario de datos con diagrama conceptual y pruebas unitarias/API.
* Frontend Learning Progress: `PNL_LEARNING_PROGRESS` integrado con endpoints reales para seleccionar usuario, crear rutas con competencias existentes, consultar progreso por ruta y actualizar progreso con evidencia manual sin duplicar reglas de transición.
* Frontend Student Dashboard: `PNL_DASHBOARD_STUDENT` implementado como pantalla principal con sidebar, resumen de estudiante, métricas reales, ruta activa, agentes especializados, progreso por competencia, recomendaciones y feedback pedagógico.
* Documento de auditoría UX/UI y prompt Stitch: `docs/design/OLI_WEB_DESIGN_AUDIT_AND_STITCH_PROMPT.md`.
* Backend Assessment MVP: módulo `assessment` con dominio, DTOs, casos de uso, repositorios, modelos SQLAlchemy, endpoints REST, migración Alembic, snapshot SQL, diccionario de datos, ADR-006 y pruebas unitarias/API.
* Sesión de base de datos con commit automático y rollback en errores.
* Auditoría de usuarios: tabla `AUD_IDENTITY_USER_LOG` con JSONB para valores previos/nuevos.
* Correcciones de calidad: naming convention de constraints, CryptContext centralizado, índice compuesto en sesiones, integridad referencial con manejo de IntegrityError.
* Autorización real (estadoful vía `X-Session-Id`): capa compartida `shared/authorization.py` con `get_current_user`, `require_role`, `get_session_id`; protegidos 10 endpoints críticos de Identity, Learning y Assessment; 2 pruebas de autorización (51 total).
* Integración Assessment → Learning Progress: `EvaluateAndSyncProgressUseCase` que orquesta evaluación + actualización de progreso con evidencia tipo `ASSESSMENT`; fallo silencioso si no existe progreso o transición inválida; mapeo `EvaluationLevel → LearningProgressStatus`.
* Frontend Admin Dashboard: `PNL_ADMIN_DASHBOARD` con 3 paneles extraídos (`UsersPanel`, `CreateExercisePanel`, `EvaluateAnswersPanel`) conectados a endpoints reales de Identity, Learning y Assessment.
* Frontend Auth UX: `UserBadge` con nombre, rol y logout en ambos dashboards; spinner de carga inicial; cierre de sesión en frontend y backend.
* Backend `GET /identity/users/me`: endpoint público autenticado que retorna perfil del usuario según `X-Session-Id`.

---

# 9. MCP CONFIGURADOS

Actualmente disponibles:

* Notion MCP
* Context7 MCP
* OpenAPI MCP
* GitHub MCP
* TestSprite MCP
* Playwright MCP

Estado:

Configurados y disponibles para integración selectiva.

---

# 10. DECISIONES ARQUITECTÓNICAS APROBADAS

DA-001

OLI utilizará Monolito Modular Evolutivo.

Estado:

Aprobado.

---

DA-002

Backend basado en FastAPI.

Estado:

Aprobado.

---

DA-003

Frontend basado en React + Vite.

Estado:

Aprobado.

---

DA-004

PostgreSQL como base de datos principal.

Estado:

Aprobado.

---

DA-005

OpenCode no podrá modificar arquitectura oficial sin ADR.

Estado:

Aprobado.

---

DA-006

Docker Compose local será el mecanismo inicial de orquestación de desarrollo para `postgres`, `backend` y `frontend`.

Estado:

Aprobado mediante `ADR-001`.

---

DA-007

Alembic será la fuente ejecutable de verdad para la evolución física de la base de datos; `database/schema/` funcionará como snapshot documental sincronizado.

Estado:

Aprobado mediante `ADR-002`.

---

DA-008

La actualización de progreso de aprendizaje deberá basarse en evidencia mínima registrada en tabla histórica y validar transiciones desde el dominio.

Estado:

Aprobado mediante `ADR-003`.

---

DA-009

OLI adoptara el blueprint arquitectonico oficial como guia de crecimiento modular, manteniendo Monolito Modular Evolutivo, Clean Architecture, DDD ligero, vertical slices y trazabilidad Panel -> Endpoint -> Use Case -> Entity -> Table.

Estado:

Aprobado mediante `ADR-004`.

---

DA-010

El frontend integrara el flujo de progreso Learning como vertical slice modular bajo `frontend/src/modules/learning`, manteniendo las reglas de transicion en el dominio backend y trazabilidad Panel -> Endpoint -> Use Case -> Entity -> Table.

Estado:

Aprobado mediante `ADR-005`.

---

DA-011

Assessment MVP se implementara con evaluacion manual inicial, sin IA ni actualizacion automatica de Learning Progress en este slice, manteniendo Assessment como bounded context separado y referenciando competencias Learning.

Estado:

Aprobado mediante `ADR-006`.

---

# 11. RIESGOS ACTUALES

R-001

Sobrediseño de arquitectura antes del MVP.

---

R-002

Exceso de documentación sin implementación real.

---

R-003

Carga excesiva de contexto si se cargan documentos redundantes sin criterio.

---

R-004

Agregar MCPs sin estrategia clara ni beneficio verificable.

---

R-005

Perder enfoque del producto real si la estructura base no evoluciona rápidamente hacia artefactos ejecutables.

---

R-006

Riesgo superado: autorización real implementada con sesiones estadoful, capa `shared/authorization.py`, header `X-Session-Id` y verificación de roles en endpoints críticos de Identity, Learning y Assessment. Mantener control en futuros endpoints para protegerlos consistentemente.

---

R-007

La ejecución local depende de Docker Desktop activo y de la disponibilidad del daemon para sostener la reproducibilidad del entorno.

---

R-008

Riesgo mitigado: se alinearon FKs e índices de `database/schema/` con Alembic para Identity Audit/Session y se aprobó `ADR-002` para definir Alembic como fuente ejecutable de verdad. Persistir control en cambios futuros para evitar nuevo drift.

---

R-009

Riesgo mitigado: Assessment ya actualiza Learning Progress mediante `EvaluateAndSyncProgressUseCase` con evidencia tipo `ASSESSMENT` y fallo silencioso ante transiciones inválidas. Mantener control en casos de uso futuros para no duplicar lógica.

---

R-010

La pantalla `PNL_LEARNING_PROGRESS` depende de usuarios y competencias existentes; mantener seeds o datos de prueba controlados para facilitar validación funcional del flujo.

---

R-011

Riesgo mitigado: Stitch MCP ya fue corregido para usar OAuth access token generado por wrapper local. Reiniciar OpenCode si el proceso MCP viejo sigue cargado en memoria.

---

R-012

Riesgo mitigado: Assessment ya actualiza Learning Progress mediante `EvaluateAndSyncProgressUseCase` con evidencia tipo `ASSESSMENT` y fallo silencioso ante transiciones inválidas. Mantener control en casos de uso futuros para no duplicar lógica.

---

R-013

`passlib` 1.7.4 es incompatible con `bcrypt` >= 4.2. El error `module 'bcrypt' has no attribute '__about__'` es atrapado y no bloquea la aplicación, pero passlib usa su propio backend. Monitorear logs de startup.

---

R-014

Alembic crea tablas con nombres en mayúsculas (ej. `"REF_IDENTITY_ROLE"`) debido a que SQLAlchemy/Alembic cita identificadores con mayúsculas en PostgreSQL. El seed debe usar modelos ORM (que manejan el quoting correctamente) y no raw SQL, que PostgreSQL doblega a minúsculas.

---

# 12. SIGUIENTE PASO OFICIAL

Prioridad Máxima

Consolidar la primera integración funcional del producto sobre la base técnica ya validada.

Orden recomendado:

1. Implementar frontend `PNL_ASSESSMENT_RESULT` conectado a los endpoints reales de Assessment.
2. Extraer paneles de AdminDashboard a componentes separados en `modules/admin/components/`.
3. Agregar indicador visual de usuario autenticado (nombre, rol, botón de logout) en ambos dashboards.

---

# 13. DESPUÉS DE LA NORMALIZACIÓN OPERATIVA

Construir:

* MCP Registry.
* Context Routes.
* Bootstrap técnico del producto.

---

# 14. DESPUÉS DEL BOOTSTRAP TÉCNICO

Iniciar construcción del producto.

Orden recomendado:

1. Backend Base.
2. Base de Datos.
3. Frontend Base.
4. Integración IA.
5. Observabilidad.
6. MVP.

---

# 15. REGLAS DE ACTUALIZACIÓN

Este documento deberá actualizarse cuando exista:

* Cambio de fase.
* Cambio de subfase.
* Nueva decisión arquitectónica.
* Nuevo ADR.
* Nuevo riesgo.
* Nuevo hito completado.
* Cambio de prioridad.

---

# 16. DEFINICIÓN DE ÉXITO

El documento será considerado exitoso cuando cualquier agente, conversación o desarrollador pueda abrir este archivo y responder inmediatamente:

1. ¿Qué es OLI?
2. ¿Dónde estamos?
3. ¿Qué ya existe?
4. ¿Qué falta?
5. ¿Cuál es el siguiente paso?
6. ¿Qué riesgos existen?
7. ¿Qué decisiones ya fueron tomadas?
8. ¿Qué no debe modificarse?

---

# ÚLTIMA ACTIVIDAD

## Actividad 1

Fecha: 2026-06-01

Área: Backend / Authentication & Authorization

Descripción: Implementada autorización estadoful real para 10 endpoints críticos de Identity, Learning y Assessment. Añadida capa compartida `backend/src/app/shared/authorization.py` con `get_session_id` (header `X-Session-Id`), `get_current_user` (validación de sesión + usuario activo + rol), y `require_role` (factory de dependencia por roles). Header `X-Session-Id` ahora opcional para evitar 422 de FastAPI, con 401 explícito cuando falta. Protegidos: listado de usuarios, cambio de estado, cierre de sesión, CRUD de competencias, rutas, progreso y ejercicios/evaluaciones. Añadidas 2 pruebas específicas de autorización (validación de 401 en todos los endpoints protegidos + header inválido). Total: 51 tests passed.

Commit recomendado: `[BACKEND] Autorización real con sesiones estadoful`

Estado: COMPLETADO

Próximo paso: Integrar evidencias formales desde Assessment hacia Learning Progress mediante caso de uso explicito.

---

## Actividad 2

Fecha: 2026-06-01

Área: Backend / Assessment

Descripción: Implementado Assessment MVP backend como bounded context separado. Añadidas entidades `Exercise`, `StudentAnswer` y `EvaluationResult`; casos de uso para crear ejercicios, registrar respuestas, listar ejercicios/respuestas, evaluar manualmente y consultar resultado; endpoints REST bajo `/api/v1/assessment`; modelos SQLAlchemy; migracion Alembic `20260601_0007`; snapshot SQL; diccionario de datos; ADR-006 y pruebas unitarias/API. Pruebas backend completas ejecutadas con `49 passed`.

Commit recomendado: `[BACKEND] Implementa Assessment MVP`

Estado: COMPLETADO

---

## Actividad 3

Fecha: 2026-06-01

Área: Backend / Assessment-Learning Integration

Descripción: Integradas evaluaciones de Assessment con Learning Progress mediante `EvaluateAndSyncProgressUseCase`. Añadido `find_by_user_and_competence` al protocolo `LearningProgressRepository` e implementación SQLAlchemy. El caso de uso orquesta evaluación + búsqueda de `LearningProgress` + actualización con evidencia tipo `ASSESSMENT`. Fallo silencioso si no existe progreso o transición inválida. Mapeo `EvaluationLevel → LearningProgressStatus`. Endpoint `POST /api/v1/assessment/evaluations` actualizado para usar el nuevo caso de uso. 4 tests unitarios nuevos para el caso de uso integrado. Total: 55 tests passed.

Commit recomendado: `[BACKEND] Integra Assessment con Learning Progress`

Estado: COMPLETADO

---

## Actividad 4

Fecha: 2026-06-02

Área: Backend / Seed & Docker / E2E Validation

Descripción:
- Migrado seed de datos del script independiente `scripts/bootstrap.py` (que fallaba por quoting en PostgreSQL) a `backend/src/app/core/seed.py` usando modelos ORM de SQLAlchemy en lugar de raw SQL, integrado en el lifespan de FastAPI.
- Corregido `docker-entrypoint.sh` para que la siembra ocurra en el ciclo de vida de la app, no en proceso separado.
- Sembrados roles (STUDENT/TEACHER/ADMIN), usuarios de prueba (`student@oli.com`/`student123`, `admin@oli.com`/`admin123`, `teacher@oli.com`/`teacher123`), y 5 competencias (VAR_INTRO, COND_BASIC, LOOPS_BASIC, SQLI_BASIC, DOCKER_INTRO).
- Verificado E2E real: login como estudiante, sesión estadoful, consulta de roles autorizada, frontend dashboard completo con métricas, agentes y progreso.
- `passlib`/`bcrypt` 4.2.x sigue siendo incompatible pero el error es atrapado (no bloquea la app). Agregado R-013.
- Documentado R-014: identificadores con mayúsculas en PostgreSQL requieren modelos ORM para quoting correcto.

Commit recomendado: `[BACKEND] Seed data via ORM en lifecycle de la app`

Estado: COMPLETADO

---

## Actividad 5

Fecha: 2026-06-02

Área: Frontend / Admin Extraction & Auth UX

Descripción:
- Extraídos 3 paneles de `AdminDashboard.jsx` a componentes separados en `modules/admin/components/`: `UsersPanel.jsx`, `CreateExercisePanel.jsx`, `EvaluateAnswersPanel.jsx`.
- Creado `shared/components/UserBadge.jsx`: componente reutilizable que muestra nombre, rol y botón de logout del usuario autenticado.
- Añadida ruta backend `GET /identity/users/me` para obtener el perfil del usuario desde la sesión activa.
- Mejorado `AuthContext`: ahora persiste perfil de usuario (`user`) además de la sesión, obtiene datos al refrescar página, cierra sesión en backend al hacer logout.
- Añadido spinner de carga en `App.jsx` mientras se verifica la sesión almacenada.
- Añadido `UserBadge` a `StudentSidebar.jsx` y al header de `AdminDashboard.jsx`.
- CSS añadido para `.user-badge` (flex row, nombre/rol/logout).
- Verificado: build frontend (50 módulos, 0 errores), tests backend (55 passed).
- `authenticator`: Se importa `UserBadge` en `AdminDashboard` y `StudentSidebar`; se inyecta `logout` que cierra sesión tanto en frontend (localStorage) como backend (`POST /sessions/{id}/end`).

Commit recomendado: `[FRONTEND] Extrae paneles admin, UserBadge, /users/me endpoint`

Estado: COMPLETADO
