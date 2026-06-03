# OLI_ARCHITECTURE_REVIEW_2026-06-02.md

# OpenCode Learning Intelligence (OLI)

## Auditoría Arquitectónica Integral

**Fecha:** 2026-06-02

**Versión:** 1.0

**Clasificación:** Documento de Auditoría Técnica

**Alcance:** Base de Datos, Backend, API, Frontend, Integración, Seguridad, Rendimiento

---

# 1. PROPÓSITO

Este documento consolida la auditoría arquitectónica completa del proyecto OLI cubriendo todas las capas del sistema: base de datos, backend, API, frontend, integración entre capas, seguridad y rendimiento.

Su objetivo es identificar hallazgos críticos, riesgos activos y definir un plan de acción de 2 días alineado con el modelo de dominio, la arquitectura oficial y las buenas prácticas de ingeniería de software.

---

# 2. HALLAZGOS POR CAPA

## 2.1 BASE DE DATOS

### Estado General: BUENO con issues de naming

| Aspecto | Estado | Detalle |
|---------|--------|---------|
| Convención de nombres | PASS | 12/12 tablas usan prefijos oficiales (REF_, LIN_, HIS_, AUD_) |
| Columnas | PASS | 12/12 tablas con columnas correctas |
| FKs | PASS | Nombres exactos entre ORM y migraciones |
| Índices | PASS | Todos los FK tienen índice dedicado excepto 2 |
| CHECK constraints | **FAIL** | 13 constraints con nombre inconsistente (ORM sin `ck_`, DB con `ck_`) |
| Diccionario de datos | PASS | 12/12 tablas documentadas |
| Seeds | PASS | ORM idempotente en lifespan de FastAPI |
| Alembic | PASS | 7 migraciones correctas, downgrade functions OK |

### Hallazgos Críticos

| ID | Severidad | Descripción | Tablas Afectadas |
|----|-----------|-------------|------------------|
| DB-01 | **CRÍTICO** | CheckConstraint naming mismatch: ORM usa `name="lin_xxx"` sin prefijo `ck_`, DB crea `ck_lin_xxx`. `alembic revision --autogenerate` genera 13 operaciones spurias de drop+create. | Todas con CHECK |
| DB-02 | MEDIO | FK naming drift en snapshot `001_identity_base.sql`: `fk_lin_identity_user_role` vs migración `fk_lin_identity_user_role_id_ref_identity_role` | Identity |
| DB-03 | MEDIO | Snapshot `006_assessment_mvp.sql` usa FK inline sin nombres explícitos | Assessment |
| DB-04 | MEDIO | Missing FK index en `LIN_LEARNING_PROGRESS.competence_id` | Learning |
| DB-05 | BAJO | Missing FK index en `AUD_IDENTITY_USER_LOG.performed_by` | Identity |
| DB-06 | BAJO | `LIN_LEARNING_PATH_COMPETENCE` sin audit columns (created_at, updated_at) | Learning |

### Diagrama de Relaciones

```
REF_IDENTITY_ROLE
  └─< LIN_IDENTITY_USER
       ├─< HIS_IDENTITY_SESSION
       ├─< AUD_IDENTITY_USER_LOG
       ├─< LIN_LEARNING_PATH
       │    └─< LIN_LEARNING_PATH_COMPETENCE
       │         └─> REF_LEARNING_COMPETENCE
       │    └─< LIN_LEARNING_PROGRESS
       │         └─< HIS_LEARNING_PROGRESS_EVIDENCE
       └─< LIN_ASSESSMENT_STUDENT_ANSWER
            ├─> LIN_ASSESSMENT_EXERCISE
            │    └─> REF_LEARNING_COMPETENCE
            └─< LIN_ASSESSMENT_EVALUATION_RESULT
```

---

## 2.2 BACKEND

### Estado General: EXCELENTE

| Aspecto | Puntuación | Detalle |
|---------|-----------|---------|
| Separación de capas | 9.5/10 | Clean Architecture correcta en 3 módulos |
| Modelado de dominio | 9.5/10 | Entidades ricas con state machines, transiciones validadas |
| Repository pattern | 10/10 | Todos usan `typing.Protocol`, implementaciones concretas correctas |
| Manejo de errores | 8.5/10 | Jerarquía limpia pero sin handler global |
| Autorización | 8/10 | Funcional pero ownership check duplicado 8x |
| Consistencia DTO | 9/10 | Frozen dataclass excepto `CreateUserDTO` |
| Calidad de tests | 8.5/10 | Aislamiento excelente, pero InMemory duplicado |

### Hallazgos Arquitectónicos

| ID | Severidad | Descripción | Ubicación |
|----|-----------|-------------|-----------|
| BE-01 | MEDIO | `authorization.py` instancia repositorios concretos directamente, violando Dependency Inversion | `shared/authorization.py:50-73` |
| BE-02 | MEDIO | Ownership check `current_user.role_code not in ("ADMIN","TEACHER") and current_user.id != user_id` duplicado 8 veces en 3 módulos | `identity/routes.py`, `learning/routes.py`, `assessment/routes.py` |
| BE-03 | MEDIO | Sin exception handler global para `OLIApplicationError`. Cada ruta mapea errores manualmente | Todos los `routes.py` |
| BE-04 | MEDIO | `assessment/routes.py` importa infraestructura de `learning` directamente, bypassing `LearningProgressSyncPort` | `assessment/presentation/routes.py:48-55` |
| BE-05 | BAJO | `CreateUserDTO` no es frozen dataclass como el resto | `identity/application/dto/` |
| BE-06 | BAJO | Repositorios InMemory duplicados en 4+ archivos de test (~15 definiciones duplicadas) | `backend/tests/` |
| BE-07 | BAJO | `User` entity carries `password_hash` — pollution de dominio con concern de infraestructura | `identity/domain/entities.py:27` |
| BE-08 | BAJO | `seed()` silently swallows exceptions en lifespan | `main.py` |

### Scorecard Backend

```
Arquitectura General:     9/10
Separación de Capas:      9.5/10
Domain-Driven Design:     9.5/10
Repository Pattern:       10/10
Manejo de Errores:        8.5/10
Autorización:             8/10
Consistencia DTOs:        9/10
Calidad de Tests:         8.5/10
DRY:                      7.5/10
SOLID:                    9/10
─────────────────────────────────
PROMEDIO GENERAL:         9/10
```

---

## 2.3 API

### Estado General: BUENO con gaps de seguridad

| Aspecto | Estado | Detalle |
|---------|--------|---------|
| Total endpoints | 25 | 1 health + 9 identity + 9 learning + 6 assessment |
| Autenticación | 80% | 20/25 con auth, 5 públicos intencionalmente |
| Naming RESTful | PASS | Plurales, métodos correctos, 201 Created |
| Validación input | PASS | Pydantic `extra="forbid"`, constraints por campo |
| Formato errores | FAIR | `HTTPException` con `detail` string, sin error codes |
| Paginación | 12% | Solo 3/25 endpoints con paginación |
| Rate limiting | **AUSENTE** | Cero protección contra abuso |

### Hallazgos de Seguridad en API

| ID | Severidad | Descripción | Ubicación |
|----|-----------|-------------|-----------|
| API-01 | **CRÍTICO** | `POST /identity/users` (registro) sin autenticación ni autorización. Cualquiera puede crear cuentas con rol ADMIN | `identity/routes.py:98-114` |
| API-02 | **CRÍTICO** | Sin rate limiting en ningún endpoint. Login puede ser brute-forceado | `main.py` — ausente |
| API-03 | **CRÍTICO** | N+1 query en `GET /learning/paths/{path_id}/details`. `find_by_id()` en loop por cada competencia | `get_learning_path_details.py:42` |
| API-04 | ALTO | `POST /learning/paths` permite a cualquier usuario crear paths para cualquier `user_id` sin ownership check | `learning/routes.py:188-203` |
| API-05 | ALTO | `PATCH /learning/progress/{id}` sin ownership verification | `learning/routes.py:269-287` |
| API-06 | ALTO | Falta `GET /assessment/exercises/{exercise_id}`. Frontend hace workaround client-side ineficiente | `assessment/routes.py` |
| API-07 | ALTO | Sin TTL/expiration de sesiones. Quedan activas indefinidamente hasta logout explícito | `authorization.py` |
| API-08 | ALTO | CORS permite `allow_methods=["*"]` y `allow_headers=["*"]` | `main.py:37-38` |
| API-09 | MEDIO | Diagnostic summary y recommendation cargan TODOS los registros en memoria en vez de usar SQL aggregates | `get_learning_diagnostic_summary.py` |
| API-10 | MEDIO | Frontend N+1 en `EvaluateAnswersPanel` — llamada individual por cada evaluación | `EvaluateAnswersPanel.jsx:27-34` |

### Matriz de Autorización

| Endpoint | Sin Auth | Autenticado | Owner | ADMIN/TEACHER | ADMIN |
|----------|----------|-------------|-------|---------------|-------|
| `GET /health` | SI | | | | |
| `GET /identity/roles` | SI | | | | |
| `POST /identity/users` | SI | | | | |
| `POST /identity/sessions` | SI | | | | |
| `GET /identity/users` | | | | SI | |
| `GET /identity/users/me` | | SI | | | |
| `GET /identity/users/{id}` | | | Owner | SI | |
| `PATCH /identity/users/{id}/status` | | | | | SI |
| `POST /identity/sessions/{id}/end` | | SI | | | |
| `POST /learning/competences` | | | | SI | |
| `GET /learning/competences` | | SI | | | |
| `POST /learning/paths` | | SI | | | |
| `GET /learning/users/{id}/paths` | | | Owner | SI | |
| `GET /learning/users/{id}/diagnostic-summary` | | | Owner | SI | |
| `GET /learning/users/{id}/next-step-recommendation` | | | Owner | SI | |
| `GET /learning/paths/{id}/progress` | | SI | | | |
| `GET /learning/paths/{id}/details` | | | Owner | SI | |
| `PATCH /learning/progress/{id}` | | SI | | | |
| `POST /assessment/exercises` | | | | SI | |
| `GET /assessment/exercises` | | SI | | | |
| `POST /assessment/answers` | | | Owner | SI | |
| `GET /assessment/users/{id}/answers` | | | Owner | SI | |
| `POST /assessment/evaluations` | | | | SI | |
| `GET /assessment/answers/{id}/evaluation` | | SI | | | |

---

## 2.4 FRONTEND

### Estado General: FUNCIONAL con problemas de rendimiento y deuda técnica

| Aspecto | Estado | Detalle |
|---------|--------|---------|
| Componentes | ~20 | bien estructurados por módulo |
| Rutas | 4 | Login, Student, Admin, redirect |
| Auth | FUNCIONAL | Session-based via localStorage |
| API client | FUNCIONAL | Fetch wrapper con ApiError |
| CSS | **PROBLEMA** | 2072 líneas, 3 capas de diseño superpuestas, 0 clases Tailwind |
| Code splitting | **AUSENTE** | Todo eager-loaded, admin code a student y viceversa |
| Memoization | **AUSENTE** | Sin React.memo, sin useCallback en ningún componente |
| Error boundaries | **AUSENTE** | Sin ErrorBoundary global |
| Testing | **AUSENTE** | Sin framework de testing configurado |
| TypeScript | **AUSENTE** | Sin tipos, sin PropTypes |

### Hallazgos Críticos de Rendimiento (SLow Frontend)

| ID | Severidad | Descripción | Impacto |
|----|-----------|-------------|---------|
| FE-01 | **CRÍTICO** | Sin code splitting. Todo el JS (210KB) se carga en cada visita. Admin code se envía a estudiantes | Carga inicial lenta |
| FE-02 | **CRÍTICO** | `index.css` tiene 2072 líneas con 3 capas de diseño superpuestas (dark theme + OLI refresh + Stitch). ~60% dead CSS | Bundle CSS inflado |
| FE-03 | **CRÍTICO** | `backdrop-filter: blur()` en 6+ elementos. Causa GPU compositing overhead, especialmente en mobile Safari | Rendering lento |
| FE-04 | ALTO | Sin React.memo() ni useCallback() en ningún componente. Cada cambio de estado re-renderiza todo el árbol | Re-renders innecesarios |
| FE-05 | ALTO | `useStudentDashboardData` retorna nuevo objeto en cada render, forzando re-render de 8 hijos | Cascada de re-renders |
| FE-06 | ALTO | `EvaluateAnswersPanel` hace N+1 llamadas API para evaluaciones (una por cada respuesta) | Latencia percibida |
| FE-07 | ALTO | 6 ubicaciones swallowed errors silenciosamente (`catch { /* ignore */ }`) | Debugging imposible |
| FE-08 | MEDIO | Sin AbortController en fetch requests. Requests stale pueden causar bugs sutiles | Memory leaks potenciales |
| FE-09 | MEDIO | Sin skeleton loaders ni spinners. Solo texto "Cargando..." | Perceived performance |
| FE-10 | MEDIO | `getExerciseById` fetcha TODOS los exercises y filtra client-side | Waste de bandwidth |
| FE-11 | MEDIO | Sidebar active state nunca se actualiza (siempre primer item) | UX degradada |
| FE-12 | BAJO | Sin React.StrictMode en `main.jsx` | Detección de bugs perdida |

### Análisis de Re-renders

```
StudentDashboard (cambia en cada API response)
  └─ useStudentDashboardData() retorna objeto nuevo
       ├─ StudentHero         → re-render completo
       ├─ NextStepPanel       → re-render completo
       ├─ DiagnosticPanel     → re-render completo
       ├─ AgentSelectionPanel → re-render completo (hardcoded data!)
       ├─ ProgressOverviewPanel → re-render completo
       ├─ FeedbackPanel       → re-render completo
       ├─ AssessmentPanel     → re-render completo (252 líneas)
       └─ StudentSidebar      → re-render completo
```

**Cada cambio de estado en el hook re-renderiza los 8 componentes hijos sin importar si sus datos cambiaron.**

### Dead Code

| Archivo | Líneas | Estado |
|---------|--------|--------|
| `LearningProgressDashboard.jsx` | 254 | No ruteado |
| `IdentityDashboard.jsx` | 186 | No ruteado |
| `LoginForm.jsx` (identity) | 37 | Solo usado por IdentityDashboard |
| `RegisterUserForm.jsx` | 61 | Solo usado por IdentityDashboard |
| `UsersTable.jsx` | 61 | Solo usado por IdentityDashboard |
| `ActiveSessionsPanel.jsx` | 32 | Solo usado por IdentityDashboard |
| `authApi.js` | 7 | Re-export puro de identityApi.js |
| **Total** | **638** | **~15% del frontend es dead code** |

### CSS Architecture Problem

```
index.css (2072 líneas)
├─ Capa 1: Dark theme original (líneas 36-666)     → DEAD, overrideada
├─ Capa 2: OLI learning refresh (líneas 1180-1527)  → DEAD, overrideada
└─ Capa 3: Stitch "Adaptive Engineering Intelligence" (líneas 1528-2072) → ACTIVA

TailwindCSS v4 importado pero NO utilizado como utility framework
0 clases Tailwind en JSX — todo usa CSS custom classes
```

---

## 2.5 INTEGRACIÓN ENTRE CAPAS

### Estado General: FUNCIONAL con acoplamiento en DI

| Aspecto | Estado | Detalle |
|---------|--------|---------|
| Frontend → API contract | 95% | Solo `getExerciseById` no tiene endpoint dedicado |
| API → Backend use cases | PASS | Routers delgados, lógica en casos de uso |
| Backend → DB | PASS | Repositorios SQLAlchemy, migraciones Alembic |
| Cross-module DI | **PROBLEMA** | Assessment wires Learning infra directly |

### Diagrama de Integración

```
┌──────────────────────────────────────────────────────────┐
│                    FRONTEND (React)                      │
│  api() → fetch → X-Session-Id header → localStorage     │
└──────────────────────┬───────────────────────────────────┘
                       │ HTTP (CORS)
┌──────────────────────▼───────────────────────────────────┐
│                    API LAYER (FastAPI)                    │
│  25 endpoints, Pydantic validation, session auth         │
└──────────────────────┬───────────────────────────────────┘
                       │ DI factories (routes.py)
┌──────────────────────▼───────────────────────────────────┐
│                APPLICATION LAYER                          │
│  Use Cases + DTOs + Protocol ports                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐           │
│  │ Identity │  │ Learning │  │ Assessment   │           │
│  └──────────┘  └──────────┘  └──────┬───────┘           │
│                                      │ LearningProgress  │
│                                      │ SyncPort (Protocol)│
└──────────────────────┬───────────────┴───────────────────┘
                       │ Protocol implementations
┌──────────────────────▼───────────────────────────────────┐
│              INFRASTRUCTURE LAYER                         │
│  SQLAlchemy repos, ORM models, session management        │
└──────────────────────┬───────────────────────────────────┘
                       │
┌──────────────────────▼───────────────────────────────────┐
│                  PostgreSQL                               │
│  12 tables, 7 migrations, FKs + indexes                  │
└──────────────────────────────────────────────────────────┘
```

### Acoplamiento Cross-Module

```
Assessment/routes.py
  ├── import UpdateLearningProgressUseCase (learning)     ← ACCEPTABLE (composition root)
  ├── import LearningProgressSyncService (learning)        ← ACCEPTABLE (composition root)
  ├── import SqlAlchemyLearningProgressRepository (learning) ← PROBLEM: concrete infra
  └── import SqlAlchemyCompetenceRepository (learning)      ← PROBLEM: concrete infra

Debería usar: LearningProgressSyncPort (Protocol) en shared/contracts/learning.py
```

---

## 2.6 SEGURIDAD

### Estado General: RIESGOS CRÍTICOS IDENTIFICADOS

| ID | Severidad | Capa | Descripción |
|----|-----------|------|-------------|
| SEC-01 | **CRÍTICO** | API | Registro sin auth: cualquiera crea cuentas con rol ADMIN |
| SEC-02 | **CRÍTICO** | API | Sin rate limiting: brute-force de login, spam de registro |
| SEC-03 | **CRÍTICO** | Frontend | Session ID en `localStorage`: vulnerable a XSS |
| SEC-04 | ALTO | API | Sin session TTL: sesiones activas indefinidamente |
| SEC-05 | ALTO | API | CORS `allow_methods=["*"]` y `allow_headers=["*"]` |
| SEC-06 | ALTO | API | `POST /learning/paths` sin ownership check |
| SEC-07 | ALTO | API | `PATCH /learning/progress/{id}` sin ownership check |
| SEC-08 | MEDIO | Frontend | Sin Content Security Policy (CSP) |
| SEC-09 | MEDIO | Frontend | Sin input sanitization client-side |
| SEC-10 | MEDIO | API | Error messages mezclan español e inglés |

### Recomendaciones de Seguridad

1. **Inmediato:** Rate limiting con `slowapi` en endpoints de auth
2. **Inmediato:** Restringir registro o agregar validación de rol
3. **Corto plazo:** Session TTL de 24h con cleanup job
4. **Corto plazo:** CORS restrictivo (`methods=["GET","POST","PATCH","OPTIONS"]`)
5. **Medio plazo:** CSP headers en frontend
6. **Medio plazo:** Evaluar httpOnly cookies vs localStorage para sessions

---

## 2.7 RENDIMIENTO

### Causa del Frontend Lento — Análisis Multifactorial

El frontend responde lento por una combinación de factores en todas las capas:

```
CAUSA RAÍZ DEL RENDIMIENTO LENTO
│
├─ FRONTEND (Impacto: ALTO)
│  ├── Sin code splitting (210KB JS eagerly loaded)
│  ├── CSS bloat (2072 líneas, 60% dead)
│  ├── backdrop-filter: blur() en 6+ elementos (GPU compositing)
│  ├── Sin memoization (re-renders completos en cada cambio)
│  ├── Sin skeleton loaders (perceived performance)
│  └── Sin lazy loading de rutas
│
├─ API (Impacto: MEDIO)
│  ├── N+1 query en path details (14 queries vs 3)
│  ├── Diagnostic/recommendation cargan todos los registros en memoria
│  ├── Sin pagination en varios endpoints
│  └── Sin caching de respuestas
│
├─ BACKEND (Impacto: BAJO)
│  ├── Session auto-commit en GET requests (transaction overhead innecesario)
│  └── 3 DB queries por request de auth (session + user + role)
│
└─ DATABASE (Impacto: BAJO)
   └── Missing index en competence_id de LIN_LEARNING_PROGRESS
```

### Estimación de Impacto

| Componente | Tiempo Estimado | Contribución al Lento |
|------------|-----------------|----------------------|
| CSS bloat + blur filters | +200-500ms | Rendering time |
| Sin code splitting | +300-600ms | Initial load |
| N+1 backend queries | +100-300ms | API latency |
| Re-renders innecesarios | +50-200ms | Interaction latency |
| Sin loading states | Percibido | User experience |
| **Total estimado** | **+650ms - 1.6s** | **Sobre una app que debería cargar en <1s** |

---

# 3. ADRs RECOMENDADOS

## ADR-016: CheckConstraint Naming Standardization

**Estado:** Propuesto

**Problema:** 13 CheckConstraint en ORM models tienen nombres sin prefijo `ck_`, mientras que la DB los crea con `ck_`. Esto causa que `alembic revision --autogenerate` genere 13 operaciones spurias.

**Decisión:** Agregar prefijo `ck_` a todos los CheckConstraint names en los 3 archivos ORM.

**Alternativas:**
- A: Agregar `ck_` a ORM (seleccionada) — cambio menor, alinea con naming convention
- B: Eliminar `name=` explícito y dejar que la convention dict genere — requiere migration para renombrar en DB
- C: No hacer nada — genera noise en cada autogenerate

**Consecuencias:**
- Positivo: Alembic autogenerate limpio
- Negativo: Requiere nueva migración para renombrar constraints existentes

---

## ADR-017: Shared Ownership Authorization Dependency

**Estado:** Propuesto

**Problema:** Ownership check duplicado 8 veces en 3 módulos: `current_user.role_code not in ("ADMIN", "TEACHER") and current_user.id != owner_id`.

**Decisión:** Crear `require_owner_or_role(*role_codes)` en `shared/authorization.py` como dependency factory.

**Alternativas:**
- A: Shared dependency (seleccionada) — elimina duplicación, mantiene consistencia
- B: Middleware global — demasiado genérico, pierde control por endpoint
- C: No cambiar — mantiene DRY violation

**Consecuencias:**
- Positivo: Elimina 8 duplicaciones, reduce riesgo de inconsistencia
- Negativo: Requiere refactor de 8 endpoints

---

## ADR-018: Global Exception Handler for Application Errors

**Estado:** Propuesto

**Problema:** Cada route handler tiene try/except manual para mapear `OLIApplicationError` a HTTP status codes. Repetitivo y propenso a inconsistencias.

**Decisión:** Registrar `@app.exception_handler(OLIApplicationError)` en `main.py` que mapee automáticamente subclases a HTTP codes.

**Mapeo:**
```
NotFound      → 404
Conflict      → 409
Validation    → 422
Authentication → 401
Authorization  → 403
```

**Consecuencias:**
- Positivo: Elimina try/except repetitivo en todos los routes.py
- Negativo: Requiere que los use cases lancen errores de aplicación consistentemente

---

## ADR-019: Frontend Route-Level Code Splitting

**Estado:** Propuesto

**Problema:** Todo el frontend (210KB JS) se carga eagerly. Admin code se envía a estudiantes. Sin lazy loading.

**Decisión:** Aplicar `React.lazy()` + `<Suspense>` en `AppRouter.jsx` para las 3 rutas principales.

**Alternativas:**
- A: React.lazy por ruta (seleccionada) — simple, impacto inmediato
- B: Bundle analyzer + manual splitting — más control, más trabajo
- C: No cambiar — mantener bundling monolítico

**Consecuencias:**
- Positivo: ~30-40% reducción en JS inicial para estudiantes
- Negativo: Loading state necesario entre rutas

---

# 4. PLAN DE ACCIÓN — 2 DÍAS

## Filosofía del Plan

El plan sigue la filosofía de `05_DOMAIN_MODEL.md`:

> Diagnosticar antes de enseñar. Enseñar antes de evaluar. Evaluar antes de avanzar.

Aplicado a ingeniería:

> Diagnosticar antes de corregir. Corregir lo crítico primero. Medir antes de optimizar. Avanzar sin perder calidad.

### Priorización

```
DÍA 1: CORRECCIONES CRÍTICAS (Sin nuevas funcionalidades)
├─ Seguridad (bloquea producción)
├─ Rendimiento frontend (impacto visible)
├─ Database drift (bloquea Alembic)
└─ Backend cleanup (calidad de código)

DÍA 2: MEJORAS FUNCIONALES + INFRAESTRUCTURA
├─ Nuevos endpoints faltantes
├─ Testing infrastructure
├─ API improvements
└─ Frontend improvements
```

---

## DÍA 1 — CORRECCIONES CRÍTICAS

### Bloque 1: Seguridad (2-3 horas)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 1.1 | Rate limiting con `slowapi` | Backend | `main.py`, `pyproject.toml` | CRÍTICO |
| 1.2 | Restringir registro: solo ADMIN puede crear usuarios con rol ADMIN | Backend | `identity/routes.py` | CRÍTICO |
| 1.3 | Ownership check en `POST /learning/paths` | Backend | `learning/routes.py` | ALTO |
| 1.4 | Ownership check en `PATCH /learning/progress/{id}` | Backend | `learning/routes.py` | ALTO |
| 1.5 | CORS restrictivo: methods=["GET","POST","PATCH","OPTIONS"] | Backend | `main.py` | ALTO |
| 1.6 | Extraer `require_owner_or_role()` shared dependency | Backend | `shared/authorization.py`, 3 routes.py | MEDIO |

### Bloque 2: Frontend Performance (3-4 horas)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 2.1 | React.lazy() + Suspense en AppRouter | Frontend | `AppRouter.jsx` | CRÍTICO |
| 2.2 | Limpiar CSS: eliminar capas 1 y 2 (dark theme + OLI refresh) | Frontend | `index.css` | CRÍTICO |
| 2.3 | Eliminar `backdrop-filter: blur()` innecesario | Frontend | `index.css` | ALTO |
| 2.4 | Agregar React.StrictMode | Frontend | `main.jsx` | BAJO |
| 2.5 | Eliminar dead code: LearningProgressDashboard, IdentityDashboard, authApi.js | Frontend | Múltiples | MEDIO |
| 2.6 | Agregar ErrorBoundary global | Frontend | `App.jsx` | ALTO |

### Bloque 3: Database Fix (1 hora)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 3.1 | Agregar `ck_` prefix a 13 CheckConstraints en ORM | Backend | 3 models.py | CRÍTICO |
| 3.2 | Agregar migration para renombrar constraints | Backend | `alembic/versions/` | CRÍTICO |
| 3.3 | Agregar index en `LIN_LEARNING_PROGRESS.competence_id` | Backend | models.py + migration | MEDIO |
| 3.4 | Agregar audit columns a `LIN_LEARNING_PATH_COMPETENCE` | Backend | models.py + migration | BAJO |
| 3.5 | Actualizar schema snapshots | Database | `database/schema/` | BAJO |

### Bloque 4: Backend Cleanup (1-2 horas)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 4.1 | Global exception handler para `OLIApplicationError` | Backend | `main.py` | MEDIO |
| 4.2 | Refactorizar `authorization.py` para usar DI | Backend | `shared/authorization.py` | MEDIO |
| 4.3 | Extract InMemory test repos to `tests/fakes.py` | Backend | `tests/fakes.py` + múltiples | MEDIO |
| 4.4 | Hacer `CreateUserDTO` frozen dataclass | Backend | `identity/application/dto/` | BAJO |
| 4.5 | Fix N+1 en `get_learning_path_details.py` (batch competence lookup) | Backend | `get_learning_path_details.py` | ALTO |

---

## DÍA 2 — MEJORAS FUNCIONALES + INFRAESTRUCTURA

### Bloque 5: Nuevos Endpoints (2 horas)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 5.1 | `GET /assessment/exercises/{exercise_id}` | Backend | `assessment/routes.py`, schemas, use case | ALTO |
| 5.2 | Actualizar frontend `getExerciseById` para usar endpoint real | Frontend | `assessmentApi.js` | ALTO |
| 5.3 | Session TTL: agregar `expires_at` a HIS_IDENTITY_SESSION | Backend | models, migration, auth | MEDIO |
| 5.4 | Agregar pagination a endpoints sin paginación | Backend | learning, assessment routes | MEDIO |

### Bloque 6: Testing Infrastructure (2-3 horas)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 6.1 | Configurar Vitest para frontend | Frontend | `package.json`, `vitest.config.js` | ALTO |
| 6.2 | Test para hook `useStudentDashboardData` | Frontend | `tests/` | ALTO |
| 6.3 | Test para routing protegido | Frontend | `tests/` | MEDIO |
| 6.4 | Test para `require_owner_or_role` | Backend | `tests/` | MEDIO |
| 6.5 | Test para global exception handler | Backend | `tests/` | MEDIO |

### Bloque 7: Frontend UX Improvements (2 horas)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 7.1 | Skeleton loaders para dashboard | Frontend | `shared/components/` | ALTO |
| 7.2 | Fix sidebar active state (scroll tracking) | Frontend | `StudentSidebar.jsx` | MEDIO |
| 7.3 | Fix silent error swallowing (6 ubicaciones) | Frontend | Múltiples | ALTO |
| 7.4 | Agregar AbortController a fetch requests | Frontend | `client.js` | MEDIO |
| 7.5 | React.memo() en componentes hijos del dashboard | Frontend | 8 componentes | MEDIO |

### Bloque 8: API Improvements (1-2 horas)

| # | Tarea | Capa | Archivos | Prioridad |
|---|-------|------|----------|-----------|
| 8.1 | Structured error responses con error codes | Backend | `shared/errors.py`, routes | MEDIO |
| 8.2 | SQL aggregates para diagnostic/recommendation | Backend | use cases | MEDIO |
| 8.3 | Pagination metadata (total, offset, limit) | Backend | responses | MEDIO |
| 8.4 | Eliminar `authApi.js` shim | Frontend | `auth/services/` | BAJO |

---

## Resumen del Plan

| Día | Bloques | Horas Estimadas | Entregable |
|-----|---------|-----------------|------------|
| Día 1 | Seguridad + Perf Frontend + DB Fix + Backend Cleanup | 7-10h | App segura, rápida, sin drift |
| Día 2 | Endpoints + Testing + UX + API | 7-10h | App funcional, testeada, mejorada |
| **Total** | **8 bloques** | **14-20h** | **MVP funcional y estable** |

---

# 5. RIESGOS

## Riesgos Activos

| ID | Severidad | Descripción | Mitigación |
|----|-----------|-------------|------------|
| R-017 | CRÍTICO | Rate limiting no implementado: login puede ser brute-forceado | Implementar slowapi en Día 1 |
| R-018 | CRÍTICO | Registro sin auth: cualquiera puede crear cuentas ADMIN | Restringir en Día 1 |
| R-019 | CRÍTICO | Frontend lento por CSS bloat + blur + sin memoization | Limpiar CSS, agregar lazy loading en Día 1 |
| R-020 | ALTO | N+1 query en path details: 14 queries vs 3 | Batch lookup en Día 1 |
| R-021 | ALTO | 638 líneas de dead code en frontend | Eliminar en Día 1 |
| R-022 | ALTO | Sin testing framework frontend | Configurar Vitest en Día 2 |
| R-023 | MEDIO | CheckConstraint drift bloquea Alembic autogenerate | Fix naming en Día 1 |
| R-024 | MEDIO | Ownership check inconsistente en 3 endpoints | Shared dependency en Día 1 |
| R-025 | MEDIO | `passlib` 1.7.4 incompatible con `bcrypt` >= 4.2 | Monitorear, no bloqueante |

## Riesgos Resueltos (Referencia)

| ID | Estado | Descripción |
|----|--------|-------------|
| R-006 | RESUELTO | Autorización real implementada |
| R-008 | RESUELTO | FK naming alineado |
| R-009 | RESUELTO | Assessment actualiza Learning Progress |
| R-014 | RESUELTO | FK naming explícito en ORM |
| R-015 | RESUELTO | Stitch MCP OAuth corregido |

---

# 6. DECISIONES PENDIENTES

| # | Decisión | Opciones | Recomendación |
|---|----------|----------|---------------|
| D-01 | ¿Migrar a TypeScript? | A: Sí gradual, B: No MVP, C: PropTypes | B: No en MVP, agregar PropTypes gradualmente |
| D-02 | ¿State management library? | A: Zustand, B: Context solo, C: Redux | B: Context es suficiente para MVP |
| D-03 | ¿CSS Modules o Tailwind utilities? | A: Tailwind utils, B: CSS Modules, C: Mantener actual | A: Migrar a Tailwind utils gradualmente |
| D-04 | ¿Error tracking (Sentry)? | A: Sí, B: No MVP | A: Sentry free tier es valioso |
| D-05 | ¿Internacionalización? | A: i18n, B: Mantener español | B: Mantener español en MVP |

---

# 7. DEFINICIÓN DE ÉXITO

La auditoría será considerada exitosa cuando:

- [ ] Los 3 hallazgos críticos de seguridad estén mitigados
- [ ] El frontend cargue en <1s (medido con Lighthouse)
- [ ] El N+1 de path details esté resuelto
- [ ] Los CheckConstraints estén alineados con la DB
- [ ] El dead code frontend esté eliminado
- [ ] Exista al menos 1 test por componente crítico del frontend
- [ ] El ownership check esté centralizado
- [ ] El plan de 2 días esté ejecutado y verificado

---

# 8. DECLARACIÓN FINAL

OLI tiene una arquitectura backend sólida (9/10) con Clean Architecture correcta, domain modeling rico y repository pattern impecable. Los issues principales están en:

1. **Seguridad:** 3 hallazgos críticos que bloquean producción
2. **Frontend:** Performance lenta por CSS bloat, sin memoization, sin code splitting
3. **API:** N+1 queries, missing endpoints, ownership gaps

El plan de 2 días prioriza corrección de seguridad + rendimiento primero, luego mejoras funcionales. Todo alineado con el modelo de dominio, la arquitectura modular y las buenas prácticas de ingeniería.

**Principio rector:**

> Avanzar sin perder calidad de arquitectura. Cada cambio debe ser trazable, testeado y alineado con la visión del producto.
