# OpenCode Learning Intelligence (OLI)

# Architecture Review — 2026-06-03

## Auditoría Integral de Arquitectura

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Diagnóstico Técnico y Plan de Avance

---

# 1. PROPÓSITO

Este documento presenta el resultado de una auditoría arquitectónica integral del proyecto OLI, cubriendo:

* Backend (FastAPI / Clean Architecture / DDD)
* Frontend (React / TailwindCSS)
* Base de datos (PostgreSQL / SQLAlchemy / Alembic)
* Integración frontend-backend
* Rendimiento
* Seguridad
* Arquitectura y separación de responsabilidades
* Modularidad y escalabilidad

El objetivo es identificar fortalezas, debilidades, riesgos y proponer un plan avanzado de 2 días que mantenga coherencia arquitectónica.

---

# 2. METODOLOGÍA

Se aplicó un análisis por capas siguiendo el modelo de arquitectura de OLI:

```text
Presentation Layer (Frontend)
        ↓
API Layer (FastAPI Routes)
        ↓
Application Layer (Use Cases / DTOs)
        ↓
Domain Layer (Entities / Repositories Protocols)
        ↓
Infrastructure Layer (ORM / Repository Implementations)
        ↓
Database Layer (PostgreSQL / Migrations)
```

Cada capa fue evaluada contra las reglas de `02_INVIOLABLE_RULES.md` y los principios de `10_ENGINEERING_GUARDRAILS.md`.

---

# 3. ESTADO ACTUAL — RESUMEN EJECUTIVO

## 3.1 Scorecard General

| Capa | Estado | Calificación |
|------|--------|-------------|
| Backend — Arquitectura | Sólida | ✅ A |
| Backend — Clean Architecture | Correcta | ✅ A- |
| Backend — Tests | Buenos | ✅ B+ |
| Frontend — Componentes | Funcional | ⚠️ B |
| Frontend — CSS | Problemático | 🔴 D |
| Frontend — Performance | Degradada | ⚠️ C+ |
| Base de datos — Schema | Sólida | ✅ A |
| Base de datos — Migraciones | Correctas | ✅ A |
| Base de datos — ORM alineación | Perfecta | ✅ A+ |
| Integración FE-BE | Correcta | ✅ A- |
| Seguridad | Sólida | ✅ A- |
| Modularidad | Buen estado | ✅ A- |
| Escalabilidad | Preparada para MVP | ⚠️ B |

---

# 4. ANÁLISIS POR CAPA

## 4.1 Backend — Arquitectura

### Fortalezas

* Clean Architecture correctamente implementada: domain → application → infrastructure → presentation.
* Repositorios abstraídos con `typing.Protocol` en domain e implementación concreta en infrastructure.
* No hay lógica de negocio en routers — todos delegan a use cases.
* DTOs son frozen dataclasses con `from_entity`, sin dependencia de Pydantic en application layer.
* Manejo de errores centralizado con jerarquía `OLIApplicationError` y handler global en `main.py`.
* No existen dependencias circulares entre módulos.

### Hallazgos

| # | Hallazgo | Severidad | Ubicación |
|---|----------|-----------|-----------|
| B-01 | `PRIVILEGED_ROLES` hardcodeado en `authorization.py` — riesgo de inconsistencia si se cambian roles | Media | `shared/authorization.py:15` |
| B-02 | `SELF_REGISTRATION_ROLE = "STUDENT"` hardcodeado en use case | Baja | `identity/application/commands/create_user.py:12` |
| B-03 | `session_ttl_minutes` definido en config pero nunca usado — sesiones nunca expiran automáticamente | Media | `core/config.py` + `shared/authorization.py` |
| B-04 | `passlib` 1.7.4 incompatible con `bcrypt` >= 4.2 — error atrapado en startup | Media | `shared/security.py` |
| B-05 | `EvaluateAndSyncProgressUseCase._try_sync_progress` silencia `ValueError` sin logging | Media | `assessment/application/commands/evaluate_and_sync_progress.py` |
| B-06 | Tests unitarios con fakes in-memory — no existen tests de integración con DB real | Media | `backend/tests/` |

### Evaluación: Backend arquitectura está **sólida**. Los hallazgos son menores y corregibles sin refactorizaciones mayores.

---

## 4.2 Backend — Módulos

| Módulo | 4 Capas | Entities | Use Cases | Endpoints | Repos Protocol | Business Logic en Domain |
|--------|---------|----------|-----------|-----------|----------------|--------------------------|
| Identity | ✅ | User, Role, Session | 8 | 9 | ✅ | No (datos puros) |
| Learning | ✅ | Competence, LearningPath, PathCompetence, Progress, Evidence | 9 | 10 | ✅ | ✅ `transition_to()` state machine |
| Assessment | ✅ | Exercise, StudentAnswer, EvaluationResult | 8 | 8 | ✅ | ✅ `mark_evaluated()`, score validation |
| Agents | Placeholder | — | — | — | — | — |
| Knowledge | Placeholder | — | — | — | — | — |
| Analytics | Placeholder | — | — | — | — | — |

**Evaluación:** Los 3 módulos activos tienen cumplimiento completo de Clean Architecture. Los 3 módulos futuros están correctamente placeholderados.

---

## 4.3 Frontend — Arquitectura y Componentes

### Fortalezas

* Code splitting por ruta con `React.lazy` + `Suspense`.
* `ErrorBoundary` global previene pantalla blanca.
* `LoadingScreen` reutilizable para estados de carga.
* `AbortController` con timeout de 15s en `api()` client.
* `React.memo` en `MetricCard` y `AgentSelectionPanel`.
* Route guards funcionales: `RequireAuth`, `RequireRole`, `PublicOnly`.
* Auth state management con Context limpio.

### Hallazgos Críticos

| # | Hallazgo | Severidad | Ubicación |
|---|----------|-----------|-----------|
| F-01 | **CSS monolítico de 2,143 líneas** — todos los estilos en un solo archivo, 3 bloques `:root` superpuestos, 5 declaraciones `body` duplicadas, media queries repetidas | 🔴 Alta | `styles/index.css` |
| F-02 | **TailwindCSS importado pero casi no utilizado** — se importa `@import "tailwindcss"` pero los componentes usan clases CSS custom. El build incluye todo Tailwind pero solo se usa ~2%. | 🔴 Alta | `styles/index.css` + componentes |
| F-03 | **`AssessmentPanel` monolítico** — 253 líneas, 10 `useState`, maneja lista de ejercicios, detalle, envío de respuestas, historial y evaluación en un solo componente | 🔴 Alta | `assessment/components/AssessmentPanel.jsx` |
| F-04 | **N+1 de evaluaciones en frontend** — `AssessmentPanel` y `EvaluateAnswersPanel` disparan N requests individuales `getAnswerEvaluation` por cada respuesta evaluada | 🔴 Alta | `assessment/components/AssessmentPanel.jsx`, `admin/components/EvaluateAnswersPanel.jsx` |
| F-05 | **`useStudentDashboardData` God Hook** — 202 líneas, 10 `useState`, 3 `useEffect` encadenados, demasiadas responsabilidades | ⚠️ Media | `learning/hooks/useStudentDashboardData.js` |
| F-06 | **`fetch()` raw bypassing `api()` client** — health checks en `AdminDashboard` y `useStudentDashboardData` usan `fetch()` directo, sin timeout ni manejo de errores | ⚠️ Media | `admin/pages/AdminDashboard.jsx`, `learning/hooks/useStudentDashboardData.js` |
| F-07 | **Service layer inconsistente** — `EvaluateAnswersPanel` llama `api()` directamente en vez de usar `assessmentApi.js`; `AuthContext` llama `/identity/users/me` via `api()` directo | ⚠️ Media | Varios archivos |
| F-08 | **Paginación hardcodeada** — `limit=100` y `limit=50` hardcodeados en funciones de servicio, sin soporte real de paginación | ⚠️ Media | `identityApi.js`, `learningApi.js`, `assessmentApi.js` |
| F-09 | **Sin página 404** — rutas desconocidas redirigen silenciosamente a `/student` | Baja | `routes/AppRouter.jsx` |
| F-10 | **Dead code CSS** — ~30-40% del CSS es reglas muertas por overrides duplicados | ⚠️ Media | `styles/index.css` |
| F-11 | **Dead exports** — `getExerciseById()` y `getActiveSessionsByUser()` exportados pero nunca importados | Baja | `assessmentApi.js`, `identityApi.js` |
| F-12 | **Tests frontend limitados** — solo 3 componentes testeados (ErrorBoundary, LoadingScreen, client) | ⚠️ Media | `src/test/` |

### Evaluación: El frontend es funcional pero tiene **deuda técnica significativa** en CSS y composición de componentes. El rendimiento percibido lento se explica principalmente por el CSS monolítico y el N+1 de evaluaciones.

---

## 4.4 Base de Datos

### Fortalezas

* 12 tablas, todas siguiendo convención `LIN_`/`HIS_`/`REF_`/`AUD_`.
* 8 migraciones Alembic lineales, sin conflictos ni branches.
* **Alineación perfecta ORM-Schema:** los 12 modelos ORM coinciden exactamente con las tablas SQL en columnas, tipos, CHECK constraints, FK names e índices.
* Índices compuestos bien diseñados: `(user_id, is_active)` en sesiones.
* Diccionario de datos completo para los 3 dominios.
* Seeds ejecutados via ORM en lifespan de FastAPI (idempotentes).

### Hallazgos

| # | Hallazgo | Severidad | Ubicación |
|---|----------|-----------|-----------|
| D-01 | No existen tests de integración que ejecute queries reales contra PostgreSQL | Media | `backend/tests/` |
| D-02 | `session_ttl_minutes` configurado pero sessions nunca expiran automáticamente — tabla `HIS_IDENTITY_SESSION` crece indefinidamente | Baja | `shared/authorization.py` |
| D-03 | `LIN_LEARNING_PROGRESS` tiene 4 FKs — potencial bottleneck en JOINs complejos pero actualmente funciona bien | Baja | Schema |

### Evaluación: La capa de datos es **la más sólida del proyecto**. Alineación perfecta ORM-Schema, migraciones limpias, convenciones correctas.

---

## 4.5 Integración Frontend-Backend

### Resultado: 28/28 llamadas del frontend mapean a endpoints existentes

| Categoría | Endpoints | Consumidos por FE | Estado |
|-----------|-----------|-------------------|--------|
| Identity | 9 | 9 | ✅ 100% |
| Learning | 10 | 10 | ✅ 100% |
| Assessment | 8 | 8 | ✅ 100% |
| Health | 1 | 1 | ✅ 100% |

**No hay endpoints huérfanos ni llamadas del frontend sin backend.** La integración es correcta.

### Hallazgos de Integración

| # | Hallazgo | Severidad |
|---|----------|-----------|
| I-01 | 2 health checks usan `fetch()` raw bypassing `api()` client — sin timeout de 15s | Media |
| I-02 | N+1 de evaluaciones: frontend dispara N requests individuales en vez de 1 batch | Alta |
| I-03 | Auth usa 3 queries secuenciales (session → user → role) por cada request autenticado | Baja (pero latencia acumulada) |

---

## 4.6 Rendimiento — Diagnóstico del Frontend Lento

### Causa Raíz Identificada

El frontend responde lento por una combinación de factores:

| Factor | Contribución | Explicación |
|--------|-------------|-------------|
| **CSS monolítico** | ALTA | 2,143 líneas de CSS en un solo archivo. El navegador debe parsear, calcular estilos y resolver conflictos entre 3 bloques `:root` y 5 declaraciones `body` duplicadas. TailwindCSS importado pero casi no utilizado agrega peso innecesario al bundle. |
| **N+1 evaluaciones** | ALTA | Al cargar respuestas evaluadas, se disparan N requests HTTP individuales. Con 10 respuestas = 11 requests. Cada request implica: resolución DNS + TCP handshake + TLS + HTTP round-trip + backend query + response parse. |
| **3 queries de auth por request** | MEDIA | Cada request autenticado ejecuta 3 queries secuenciales (session → user → role). Con 5+ requests paralelos al cargar dashboard = 15+ queries solo para auth. |
| **Health check sin timeout** | MEDIA | `fetch()` raw sin `AbortController` — si backend tarda, el health check cuelga indefinidamente bloqueando el estado de carga. |
| **God Hook con waterfall** | BAJA | `useStudentDashboardData` hace requests encadenados (competences → paths → details). El waterfall es intencional (cascada de datos), pero el estado se actualiza múltiples veces causando re-renders. |

### Estimación de Impacto

En condiciones normales (backend local, PostgreSQL local):
* Carga inicial del dashboard: ~2-4 segundos percibidos (vs <1s ideal)
* Carga de evaluaciones: ~1-3 segundos adicionales con 5+ respuestas evaluadas

En condiciones de red real (backend remoto):
* Estos tiempos se multiplican por latencia de red
* N+1 de evaluaciones puede llegar a 5-10 segundos

---

## 4.7 Seguridad

### Fortalezas

* Autenticación basada en sesiones con validación en cada request.
* Autorización basada en roles (ADMIN, TEACHER, STUDENT).
* Ownership checks centralizados con `ensure_owner_or_role`.
* Rate limiting en endpoints sensibles (login, registro).
* CORS restrictivo configurable.
* Registro público restringido a rol STUDENT.
* Input validation con Pydantic en todos los endpoints.
* Sin secretos hardcodeados en código fuente.
* `passlib`/`bcrypt` para hashing de passwords.

### Hallazgos

| # | Hallazgo | Severidad |
|---|----------|-----------|
| S-01 | Sesiones nunca expiran automáticamente — `session_ttl_minutes` definido pero no aplicado | Media |
| S-02 | No existe mecanismo de refresh token ni renovación de sesión | Baja (MVP) |
| S-03 | CORS no tiene configuración de producción documentada | Baja |
| S-04 | `passlib` incompatibilidad con `bcrypt` >= 4.2 — error atrapado pero monitoreo débil | Media |

### Evaluación: Seguridad es **sólida para MVP**. Ownership, rate limiting y autorización están bien implementados.

---

## 4.8 Arquitectura — Separación de Responsabilidades

### Evaluación por Principio

| Principio | Estado | Evidencia |
|-----------|--------|-----------|
| **Single Responsibility** | ✅ PASS | Cada use case tiene una responsabilidad. Cada endpoint delega a un use case. |
| **Open/Closed** | ✅ PASS | Nuevos módulos se agregan sin modificar existentes. |
| **Liskov Substitution** | ✅ PASS | Repositorios Protocol permiten intercambiar implementaciones. |
| **Interface Segregation** | ✅ PASS | Protocolos de repositorio son pequeños y específicos. |
| **Dependency Inversion** | ✅ PASS | Domain no depende de infrastructure. Use cases dependen de protocols. |
| **KISS** | ⚠️ PARCIAL | Backend KISS. Frontend tiene complejidad innecesaria en CSS y AssessmentPanel. |
| **YAGNI** | ⚠️ PARCIAL | Módulos agents/knowledge/analytics son placeholders correctos. Pero CSS tiene features no usadas (Tailwind importado sin usar). |
| **DRY** | ⚠️ PARCIAL | Backend DRY. Frontend tiene patrones duplicados (health check raw fetch en 2 lugares, N+1 evaluation loading en 2 componentes). |

---

## 4.9 Modularidad y Escalabilidad

### Modularidad

* Backend: Los 3 módulos activos están correctamente separados por bounded context.
* Frontend: Módulos separados por dominio (identity, learning, assessment, admin).
* Cross-module references son mínimas y usan protocols/contracts.

### Escalabilidad

| Aspecto | Estado | Notas |
|---------|--------|-------|
| Nuevo módulo backend | ✅ Listo | Copiar estructura de módulo existente, agregar routes en router.py |
| Nuevo módulo frontend | ✅ Listo | Crear directorio bajo modules/, agregar ruta lazy en AppRouter |
| Nuevos endpoints | ✅ Listo | Seguir patrón existente: schema → use case → route |
| Nuevos roles | ⚠️ Parcial | Requiere actualizar `PRIVILEGED_ROLES` en authorization.py +种子 |
| Nuevos agentes IA | Pendiente | Módulo agents es placeholder |
| Escalabilidad DB | ✅ OK | PostgreSQL, índices correctos, tablas bien normalizadas |
| Escalabilidad horizontal | Pendiente | Docker Compose es dev-only, sin nginx, sin healthchecks en frontend |

---

# 5. INVENTARIO DE RIESGOS

| # | Riesgo | Probabilidad | Impacto | Mitigación |
|---|--------|-------------|---------|------------|
| R-01 | CSS monolítico degrada rendimiento y mantenibilidad | Alta | Alto | Migrar a CSS modular + Tailwind utility classes |
| R-02 | N+1 evaluaciones causa latencia percibida | Alta | Alto | Crear batch endpoint en backend |
| R-03 | `passlib`/`bcrypt` incompatibilidad puede causar fallos en autenticación | Media | Alto | Migrar a `bcrypt` directo o pin `bcrypt<4.2` |
| R-04 | Sesiones nunca expiran — acumulación de datos y riesgo de seguridad | Media | Medio | Implementar TTL check en `get_current_user` |
| R-05 | Sin tests de integración — cambios pueden romper funcionalidad sin detección | Media | Medio | Agregar tests de integración con DB |
| R-06 | God Hook puede causar bugs难de depurar en dashboard | Media | Bajo | Decomponer en hooks especializados |
| R-07 | Docker setup es dev-only — no preparado para despliegue real | Baja | Medio | Agregar nginx, healthchecks, production Dockerfile |

---

# 6. PLAN AVANZADO — 2 DÍAS

## Filosofía del Plan

El plan sigue los principios de `05_DOMAIN_MODEL.md`:

> Diagnosticar antes de enseñar.
> Enseñar antes de evaluar.
> Evaluar antes de avanzar.

Y de `10_ENGINEERING_GUARDRAILS.md`:

> Pensar → Diseñar → Validar → Implementar

**Prioridad:** Resolver los problemas que más afectan la experiencia del estudiante (rendimiento) y la mantenibilidad del código (CSS, componentes monolíticos), sin romper funcionalidad existente.

**Restricciones:**
* No sobreingeniar.
* No romper funcionalidad existente.
* Mantener trazabilidad.
* Cada cambio debe ser testeable.
* KISS/YAGNI: solo lo que el producto necesita.

---

## DÍA 1 — Rendimiento y CSS

### Bloque 1: Corregir N+1 de Evaluaciones (Backend + Frontend)

**Dominio afectado:** Assessment
**Bounded context:** Assessment ↔ Learning
**ADR existente:** ADR-006 (Assessment MVP)
**Alternativa más simple:** Modificar el endpoint existente para incluir evaluación en la respuesta

**Objetivo:** Eliminar el patrón N+1 que causa latencia innecesaria al cargar evaluaciones.

**Diseño:**

```text
ANTES (N+1):
GET /assessment/users/{id}/answers  →  N answers
  └→ GET /assessment/answers/{a1}/evaluation  (1 request)
  └→ GET /assessment/answers/{a2}/evaluation  (1 request)
  └→ ... (N requests)

DESPUÉS (1 query):
GET /assessment/users/{id}/answers?include_evaluation=true
  →  N answers with evaluation embedded (1 request)
```

**Implementación:**

1. **Backend:** Modificar `ListUserAnswersUseCase` para aceptar parámetro `include_evaluation: bool`. Cuando es `true`, hacer JOIN con `EvaluationResult` y retornar evaluación embebida en el DTO de respuesta.

2. **Backend:** Agregar nuevo DTO `StudentAnswerWithEvaluationDTO` que extienda `StudentAnswerDTO` con campos opcionales de evaluación.

3. **Backend:** Modificar endpoint `GET /assessment/users/{user_id}/answers` para aceptar query param `include_evaluation`.

4. **Frontend:** Modificar `getUserAnswers()` en `assessmentApi.js` para pasar `include_evaluation=true`.

5. **Frontend:** Modificar `AssessmentPanel` y `EvaluateAnswersPanel` para usar la evaluación embebida en vez de requests individuales.

6. **Tests:** Agregar test unitario del use case con `include_evaluation=True` y test del endpoint.

**Riesgos:**
* Respuesta más grande por includes. Mitigación: solo incluir cuando se pide explícitamente.
* Backward compatible: el parámetro es opcional, default `false`.

---

### Bloque 2: CSS Modular (Frontend)

**Dominio afectado:** Frontend transversal
**Bounded context:** Presentation Layer
**Alternativa más simple:** Separar el CSS actual en archivos por módulo, consolidar variables

**Objetivo:** Reducir el CSS monolítico de 2,143 líneas a módulos manejables, eliminar dead code, consolidar design tokens.

**Diseño:**

```text
ANTES:
styles/
└── index.css (2,143 líneas, todo junto)

DESPUÉS:
styles/
├── tokens.css          (variables :root consolidadas, ~50 líneas)
├── base.css            (reset, body, tipografía, ~100 líneas)
├── auth.css            (login, ~150 líneas)
├── student.css         (dashboard estudiante, ~400 líneas)
├── admin.css           (dashboard admin, ~200 líneas)
├── assessment.css      (evaluaciones, ~150 lílines)
├── components.css      (LoadingScreen, ErrorBoundary, UserBadge, ~80 líneas)
└── utilities.css       (clases helper, ~100 líneas)
```

**Implementación:**

1. **Consolidar design tokens:** Un solo bloque `:root` con todas las variables. Eliminar los 3 bloques superpuestos.

2. **Eliminar dead CSS:** Remover 5 declaraciones `body` duplicadas (mantener solo la última), eliminar selectores repetidos.

3. **Separar por módulo:** Extraer estilos de cada módulo a su propio archivo CSS.

4. **Eliminar Tailwind import pesado:** O bien:
   - Opción A: Eliminar `@import "tailwindcss"` y quedarse con CSS custom (simpler, menos peso).
   - Opción B: Migrar gradualmente a Tailwind utility classes (más trabajo, mejor a largo plazo).
   - **Recomendación:** Opción A por ahora (KISS). Tailwind se puede integrar gradualmente después.

5. **Actualizar imports:** `index.css` importa todos los archivos modularizados.

6. **Verificar:** Build exitoso, sin regresiones visuales.

**Riesgos:**
* Regresiones visuales. Mitigación: verificar build + screenshots antes/después.
* Archivos múltiples pueden ser más difíciles de navegar. Mitigación: mantener `index.css` como orquestador.

---

### Bloque 3: Health Checks a través de `api()` Client (Frontend)

**Dominio afectado:** Frontend transversal
**Alternativa más simple:** Reemplazar 2 llamadas `fetch()` raw con `api()`

**Objetivo:** Unificar manejo de errores y timeouts en todas las llamadas HTTP.

**Implementación:**

1. Reemplazar `fetch(\`${appConfig.apiBaseUrl}/health\`)` en `useStudentDashboardData.js` con `api('/health')`.
2. Reemplazar `fetch(\`${appConfig.apiBaseUrl}/health\`)` en `AdminDashboard.jsx` con `api('/health')`.
3. Agregar función `getHealth()` en un service compartido o en `client.js`.
4. Verificar que el timeout de 15s se aplique correctamente.

**Riesgos:** Mínimos. Cambio simple y bajo.

---

### Bloque 4: Service Layer Consistency (Frontend)

**Dominio afectado:** Frontend transversal
**Alternativa más simple:** Mover llamadas directas `api()` a los service modules correspondientes

**Implementación:**

1. Mover `api('/identity/users/me')` de `AuthContext.jsx` a `identityApi.js` como `getCurrentUser()`.
2. Mover `api('/assessment/evaluations', ...)` de `EvaluateAnswersPanel.jsx` a `assessmentApi.js` como `createEvaluation()`.
3. Actualizar imports en los componentes afectados.
4. Eliminar dead exports: `getExerciseById()` de `assessmentApi.js` y `getActiveSessionsByUser()` de `identityApi.js`.

---

## DÍA 2 — Componentes, Tests y Seguridad

### Bloque 5: Decomposición de AssessmentPanel (Frontend)

**Dominio afectado:** Assessment
**Alternativa más simple:** Extraer sub-componentes manteniendo el mismo archivo de estilos

**Objetivo:** Reducir complejidad de `AssessmentPanel` de 253 líneas a componentes manejables.

**Diseño:**

```text
ANTES:
AssessmentPanel.jsx (253 líneas, 10 useState)

DESPUÉS:
AssessmentPanel.jsx (~80 líneas, orquestador)
├── ExerciseSelector.jsx (~40 líneas, lista de ejercicios)
├── ExerciseDetail.jsx (~50 líneas, detalle del ejercicio seleccionado)
├── AnswerForm.jsx (~30 líneas, formulario de envío)
└── AnswerHistoryList.jsx (~50 líneas, historial de respuestas)
```

**Implementación:**

1. Extraer `ExerciseSelector` — recibe lista de ejercicios, maneja selección.
2. Extraer `ExerciseDetail` — muestra detalle del ejercicio seleccionado.
3. Extraer `AnswerForm` — formulario para enviar respuesta.
4. Extraer `AnswerHistoryList` — lista de respuestas del usuario con evaluación.
5. `AssessmentPanel` se convierte en orquestador que compone los 4 sub-componentes.
6. Mover estados relevantes a cada sub-componente (reducir de 10 a ~3-4 `useState` en el orquestador).

**Riesgos:**
* Complejidad de pasar props. Mitigación: usar un objeto de estado compartido o prop drilling controlado.

---

### Bloque 6: Decomposición de useStudentDashboardData (Frontend)

**Dominio afectado:** Learning
**Alternativa más simple:** Separar en hooks especializados, cada uno con su responsibility

**Implementación:**

1. Extraer `useHealthCheck()` — maneja health check con `api()`.
2. Extraer `useCompetences()` — carga competencias.
3. Extraer `useLearningDashboard(userId)` — carga paths, diagnostic, recommendation, path details.
4. `useStudentDashboardData` se convierte en compositor que usa los 3 hooks.
5. Reducir de 10 `useState` a ~2-3 por hook.

---

### Bloque 7: Resolver passlib/bcrypt (Backend)

**Dominio afectado:** Identity / Shared
**Alternativa más simple:** Migrar de `passlib` a `bcrypt` directo (ya está instalado)

**Implementación:**

1. Reemplazar `CryptContext(schemes=["bcrypt"])` de passlib con `bcrypt` directo:
   ```python
   import bcrypt
   def hash_password(password: str) -> str:
       return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
   def verify_password(plain: str, hashed: str) -> bool:
       return bcrypt.checkpw(plain.encode(), hashed.encode())
   ```
2. Eliminar dependencia de `passlib` de `pyproject.toml`.
3. Actualizar tests que usan passlib.
4. Verificar que el seed funciona con el nuevo hashing.
5. Ejecutar migración si es necesario (no debería serlo — password_hash no cambia de formato).

**Riesgos:**
* passwords existentes podrían no ser verificables. Mitigación: bcrypt produce hashes compatibles. Verificar con datos de prueba.

---

### Bloque 8: Session TTL (Backend)

**Dominio afectado:** Identity
**Alternativa más simple:** Agregar check de TTL en `get_current_user` sin tabla nueva

**Implementación:**

1. En `get_current_user()`, después de cargar la sesión, verificar:
   ```python
   if session.created_at + timedelta(minutes=settings.session_ttl_minutes) < datetime.utcnow():
       session.is_active = False
       session.ended_at = datetime.utcnow()
       db.commit()
       raise OLIAuthenticationError("Session expired")
   ```
2. No requiere nueva tabla ni migración — usa campos existentes.
3. Agregar test unitario para sesión expirada.

**Riesgos:** Mínimos. Es un check adicional en un flujo existente.

---

### Bloque 9: Tests de Integración (Backend)

**Dominio afectado:** Transversal
**Alternativa más simple:** Usar SQLite en memoria para tests de integración

**Implementación:**

1. Crear `backend/tests/integration/` directory.
2. Configurar fixture que crea engine SQLite en memoria y ejecuta todas las migraciones.
3. Crear tests de integración para los flujos críticos:
   * Login → sesion → listar datos protegidos → logout
   * Crear competencia → crear ruta → actualizar progreso → diagnosticar
   * Crear ejercicio → enviar respuesta → evaluar → sync progress
4. Ejecutar como suite separada: `pytest -m integration`.

**Riegos:**
* SQLite no soporta todos los features de PostgreSQL (JSONB, ciertos CHECK). Mitigación: usar SQLite solo para tests de lógica, no de schema.

---

### Bloque 10: Actualización de Documentación

**Implementación:**

1. Actualizar `07_PROJECT_STATE.md` con los cambios realizados.
2. Crear ADR para cada decisión técnica nueva:
   * ADR-020: Batch evaluation endpoint
   * ADR-021: CSS modular architecture
   * ADR-022: passlib → bcrypt migration
3. Actualizar `CHANGELOG.md`.
4. Generar commits descriptivos siguiendo convención `[AREA] Acción`.

---

# 7. ORDEN DE EJECUCIÓN RECOMENDADO

```text
DÍA 1:
Mañana:
  Bloque 1: N+1 evaluaciones (backend) — mayor impacto en rendimiento
  Bloque 2: CSS modular (frontend) — mayor impacto en mantenibilidad

Tarde:
  Bloque 3: Health checks via api() — rápido, bajo riesgo
  Bloque 4: Service layer consistency — rápido, bajo riesgo

DÍA 2:
Mañana:
  Bloque 5: AssessmentPanel decomposition — alto impacto en mantenibilidad
  Bloque 6: useStudentDashboardData decomposition — impacto medio

Tarde:
  Bloque 7: passlib → bcrypt — seguridad
  Bloque 8: Session TTL — seguridad
  Bloque 9: Integration tests — calidad
  Bloque 10: Documentation — trazabilidad
```

---

# 8. CRITERIOS DE ÉXITO

Al finalizar los 2 días:

| Criterio | Métrica |
|----------|---------|
| N+1 eliminado | 0 requests individuales de evaluación al cargar respuestas |
| CSS reducido | < 1,500 líneas totales (vs 2,143 actuales) |
| Dead CSS eliminado | 0 declaraciones `body` duplicadas, 0 bloques `:root` superpuestos |
| Componentes decomuestos | AssessmentPanel < 100 líneas, useStudentDashboardData < 80 líneas |
| Health checks unificados | 0 llamadas `fetch()` raw |
| passlib eliminado | 0 dependencias de passlib |
| Session TTL activo | Sesiones expiran después de 24h |
| Tests de integración | >= 3 tests de integración con DB |
| Build exitoso | `npm run build` sin errores, `pytest` sin errores |
| Sin regresiones | Todos los flujos funcionales intactos |

---

# 9. DECLARACIÓN FINAL

El proyecto OLI tiene una **base arquitectónica sólida**. El backend sigue Clean Architecture y DDD correctamente. La base de datos está perfectamente alineada. La integración frontend-backend es correcta al 100%.

Los problemas principales están en el **frontend**: CSS monolítico que degrada rendimiento y mantenibilidad, y componentes demasiado grandes que dificultan el desarrollo iterativo.

El plan de 2 días prioriza:
1. **Rendimiento** (N+1 evaluaciones) — impacto inmediato en experiencia del estudiante.
2. **Mantenibilidad** (CSS modular, componentes decomuestos) — impacto en velocidad de desarrollo futuro.
3. **Seguridad** (passlib → bcrypt, session TTL) — cierre de deuda técnica.
4. **Calidad** (tests de integración) — confianza en cambios futuros.

Cada bloque es independiente y puede completarse sin afectar los demás. Si un bloque falla, los demás pueden ejecutarse de forma aislada.

---

# APÉNDICE: RESPUESTAS A PREGUNTAS OBLIGATORIAS

## 1. ¿Qué dominio afecta?

Los 10 bloques afectan:
* **Identity** (Bloques 7, 8)
* **Learning** (Bloques 1, 6)
* **Assessment** (Bloques 1, 5)
* **Presentation transversal** (Bloques 2, 3, 4)
* **Quality transversal** (Bloques 9, 10)

## 2. ¿Qué bounded context afecta?

* Assessment bounded context (Bloques 1, 5)
* Identity bounded context (Bloques 7, 8)
* Presentation bounded context (Bloques 2, 3, 4, 6)
* Cross-cutting concerns (Bloques 9, 10)

## 3. ¿Existe ADR?

* ADR-006 (Assessment MVP) — el Bloque 1 extiende el endpoint existente sin romper el bounded context.
* ADR-016 a ADR-019 — mantenerse alineados con decisiones previas.

## 4. ¿Existe alternativa más simple?

* Bloque 1: Sí — modificar endpoint existente en vez de crear nuevo.
* Bloque 2: Sí — separar CSS existente en vez de migrar a framework nuevo.
* Bloque 5: Sí — extraer sub-componentes en vez de reescribir.
* Bloque 7: Sí — usar bcrypt directo (ya instalado) en vez de librería nueva.

## 5. ¿Genera acoplamiento?

* Ningún bloque genera acoplamiento nuevo.
* Los bloques de frontend son internos (componentes → hooks → services).
* El Bloque 1 (batch endpoint) es una extensión natural del bounded context Assessment.
* El Bloque 8 (session TTL) es un check interno de Identity.
