# Anchored Summary — Sprint Auth+Admin Frontend

## Goal
Completar el flujo de autenticación en el frontend (login, sesión, headers) y construir los paneles de administración (creación de ejercicios, evaluación de respuestas, gestión de usuarios) que consumen datos reales del backend protegido.

## Constraints & Preferences
- Toda llamada al backend debe pasar por `shared/api/client.js` que inyecta `X-Session-Id` desde `localStorage`.
- AuthContext es el único punto de entrada a la sesión; LoginPage redirige automáticamente al dashboard al loguearse.
- StudentDashboard (`?view=student`) y AdminDashboard (`?view=admin`) se alternan vía query param.
- No se duplican reglas de negocio en frontend; solo se consume la API.

## Progress
### Done
- `frontend/src/shared/api/client.js`: fetch wrapper con inyección automática de `X-Session-Id`, clase `ApiError`, `getStoredSessionId`/`setStoredSessionId`.
- `frontend/src/shared/auth/AuthContext.jsx`: proveedor React que persiste sesión en localStorage, expone `login(email, password)` y `logout()`.
- `frontend/src/modules/auth/pages/LoginPage.jsx`: pantalla de login con validación, error handling y redirección automática al dashboard.
- `frontend/src/modules/auth/services/authApi.js`: API calls protegidas (getRoles, getUsers, updateUserStatus, etc.).
- Refactor completo de `identityApi.js`, `learningApi.js`, `assessmentApi.js` para usar `shared/api/client.js` en lugar de fetch directo.
- `frontend/src/modules/admin/pages/AdminDashboard.jsx`: panel administrador con tres secciones:
  - **CreateExercisePanel**: formulario de creación de ejercicios (competencia, título, instrucciones, tipo, dificultad) con feedback visual.
  - **EvaluateAnswersPanel**: selector de estudiante, listado de respuestas, formulario de evaluación (score, nivel, feedback) con actualización en tiempo real.
  - **UsersPanel**: tabla de usuarios con cambio de estado en selector inline.
- `frontend/src/app/App.jsx`: enrutamiento por query param (`?view=admin` o default student), envuelto en `AuthProvider`.
- CSS: estilos para auth-shell, auth-card, auth-form, admin-eval-layout, admin-eval-item, admin-eval-form, etc.
- Build frontend verificado. Backend 55 tests passed.

### In Progress
- (none)

### Blocked
- (none)

## Key Decisions
- **Ruteo por query param** en lugar de React Router para mantener cero dependencias externas; `?view=admin` cambia entre Student y Admin dashboard.
- **localStorage** para persistir session ID; `api()` lo inyecta automáticamente en todas las requests.
- AdminDashboard y StudentDashboard son páginas separadas que comparten el mismo AuthProvider, no sub-rutas anidadas.
- EvaluateAnswersPanel usa `api` importado directamente (no el dynamic import) para la evaluación real.

## Next Steps
- Refactor AdminDashboard para extraer `CreateExercisePanel`, `EvaluateAnswersPanel`, `UsersPanel` como componentes separados en `modules/admin/components/`.
- Agregar indicador visual del usuario autenticado (nombre, rol, botón de logout) en el StudentDashboard.
- Agregar pantalla de "carga inicial" (spinner) mientras AuthProvider verifica la sesión almacenada.
- End-to-end testing con Docker Compose: login → crear ejercicio → responder → evaluar → ver progreso actualizado.

## Critical Context
- El backend exige `X-Session-Id` en todos los endpoints excepto `/health`. Sin el header se obtiene 401.
- `frontend/src/modules/identity/services/identityApi.js` ahora redirige a `shared/api/client.js` (aún mantiene `login()` y `createUser()` por compatibilidad con IdentityDashboard, que actualmente no se renderiza en producción).
- El StudentDashboard original (`LearningProgressDashboard.jsx`) y `IdentityDashboard.jsx` siguen existiendo pero ya no se renderizan desde `App.jsx`.
- `api()` no redirige automáticamente al login en 401; el error se propaga al caller. Esto es intencional para no ocultar errores de red.

## Relevant Files
- `frontend/src/shared/api/client.js` — Cliente HTTP compartido
- `frontend/src/shared/auth/AuthContext.jsx` — Contexto de autenticación
- `frontend/src/modules/auth/pages/LoginPage.jsx` — Pantalla de login
- `frontend/src/modules/auth/services/authApi.js` — API de identidad protegida
- `frontend/src/modules/admin/pages/AdminDashboard.jsx` — Panel administrador completo
- `frontend/src/app/App.jsx` — Enrutamiento base con AuthProvider
- `frontend/src/styles/index.css` — Estilos (auth, admin-eval)
- `frontend/src/modules/assessment/services/assessmentApi.js` — Refactorizado a shared client
- `frontend/src/modules/learning/services/learningApi.js` — Refactorizado a shared client
- `frontend/src/modules/identity/services/identityApi.js` — Refactorizado a shared client
