# ADR-016: CheckConstraint Naming Standardization

# OpenCode Learning Intelligence (OLI)

## ADR-016

**Fecha:** 2026-06-02

**Estado:** Propuesto

**Decisor:** Arquitecto Senior

---

## 1. CONTEXTO

Los 13 CheckConstraint en los 3 archivos ORM de Identity, Learning y Assessment tienen nombres sin el prefijo `ck_`, mientras que las migraciones Alembic los crean con el prefijo `ck_` (por la naming convention dict en `shared/db/base.py`).

Esto causa que `alembic revision --autogenerate` genere 13 operaciones spurias de drop+create en cada ejecución, creando noise y riesgo de DDL accidental.

## 2. DECISIÓN

Agregar prefijo `ck_` a todos los CheckConstraint `name=` en los 3 archivos ORM.

Ejemplo:
```python
# ANTES (ORM)
CheckConstraint(status.in_(...), name="lin_identity_user_status")

# DESPUÉS (ORM)
CheckConstraint(status.in_(...), name="ck_lin_identity_user_status")
```

## 3. ALTERNATIVAS

| Alternativa | Ventaja | Desventaja | Selección |
|------------|---------|------------|-----------|
| A: Agregar `ck_` a ORM | Cambio menor, alinea naming | Requiere migración para renombrar | **SELECCIONADA** |
| B: Eliminar `name=` y dejar convention dict | Más automático | Requiere migración para renombrar, pierde control explícito | Rechazada |
| C: No hacer nada | Sin cambios | Alembic autogenerate genera noise permanente | Rechazada |

## 4. CONSECUENCIAS

- Positivo: Alembic autogenerate limpio, sin operaciones spurias
- Positivo: Consistencia entre ORM, migraciones y naming convention
- Negativo: Requiere 1 migración para renombrar 13 constraints existentes
- Negativo: Si hay datos que dependan de los nombres de constraints, afecta dependencias
