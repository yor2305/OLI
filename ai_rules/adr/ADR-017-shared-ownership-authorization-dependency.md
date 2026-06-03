# ADR-017: Shared Ownership Authorization Dependency

# OpenCode Learning Intelligence (OLI)

## ADR-017

**Fecha:** 2026-06-02

**Estado:** Propuesto

**Decisor:** Arquitecto Senior

---

## 1. CONTEXTO

El patrón de autorización por ownership está duplicado 8 veces en 3 módulos:

```python
if current_user.role_code not in ("ADMIN", "TEACHER") and current_user.id != owner_id:
    raise HTTPException(status_code=403, detail="No tienes permiso...")
```

Esta duplicación viola DRY y crea riesgo de inconsistencia si se modifica un patrón y no los demás.

## 2. DECISIÓN

Crear `require_owner_or_role(*role_codes)` como factory en `shared/authorization.py` que retorne un `Depends()` verificando ownership O rol permitido.

## 3. ALTERNATIVAS

| Alternativa | Ventaja | Desventaja | Selección |
|------------|---------|------------|-----------|
| A: Shared dependency | Elimina duplicación, consistente | Requiere refactor de 8 endpoints | **SELECCIONADA** |
| B: Middleware global | Cubre todos los endpoints | Demasiado genérico, pierde control por endpoint | Rechazada |
| C: No cambiar | Sin cambios | Mantiene DRY violation, riesgo de inconsistencia | Rechazada |

## 4. CONSECUENCIAS

- Positivo: Elimina 8 duplicaciones de código
- Positivo: Un solo punto de cambio para lógica de autorización
- Negativo: Requiere refactor de 8 endpoints existentes
- Negativo: Patrón más complejo que el check inline actual
