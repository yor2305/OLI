# ADR-018: Global Exception Handler for Application Errors

# OpenCode Learning Intelligence (OLI)

## ADR-018

**Fecha:** 2026-06-02

**Estado:** Propuesto

**Decisor:** Arquitecto Senior

---

## 1. CONTEXTO

Cada route handler tiene bloques try/except repetitivos para mapear `OLIApplicationError` y sus subclases a HTTP status codes. Esto crea duplicación y riesgo de inconsistencia entre módulos.

## 2. DECISIÓN

Registrar un `@app.exception_handler(OLIApplicationError)` global en `main.py` que mapee automáticamente las subclases a HTTP status codes:

```python
@.exception_handler(OLIApplicationError)
async def application_error_handler(request, exc):
    status_map = {
        NotFoundError: 404,
        ConflictError: 409,
        ValidationError: 422,
        AuthenticationError: 401,
        AuthorizationError: 403,
    }
    return JSONResponse(status_code=status_map.get(type(exc), 500), content={"detail": str(exc)})
```

## 3. ALTERNATIVAS

| Alternativa | Ventaja | Desventaja | Selección |
|------------|---------|------------|-----------|
| A: Global handler | Elimina duplicación, consistente | Requiere que use cases lancen errores consistentemente | **SELECCIONADA** |
| B: Exception middleware | Más flexible | Más complejo, harder de debuggear | Rechazada |
| C: No cambiar | Sin cambios | Mantiene duplicación | Rechazada |

## 4. CONSECUENCIAS

- Positivo: Elimina try/except repetitivo en todos los routes.py
- Positivo: Mapeo consistente de errores a HTTP codes
- Positivo: Los routes.py se vuelven más delgados
- Negativo: Requiere que los use cases lancen errores de aplicación consistentemente (no ValueError directo)
- Negativo: Cambio en comportamiento si algún route handler tenía lógica adicional en el catch
