# ADR-011 - Routing declarativo en frontend

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

El frontend seleccionaba dashboard con `?view=admin`. Este enfoque no escala para rutas protegidas, navegacion clara ni autorizacion por rol.

## Decision

Adoptar `react-router-dom` con rutas declarativas:

* `/login`
* `/student`
* `/admin`

Agregar guardas `RequireAuth`, `RequireRole` y `PublicOnly`.

## Alternativas consideradas

### Mantener query params

Rechazada por baja escalabilidad y baja claridad operativa.

## Consecuencias

* Navegacion mas profesional y trazable.
* `/admin` queda protegido por rol `ADMIN` o `TEACHER`.
* Se requiere mantener `AuthContext` como fuente de sesion.

## Verificacion

* `npm run build` ejecutado correctamente.
