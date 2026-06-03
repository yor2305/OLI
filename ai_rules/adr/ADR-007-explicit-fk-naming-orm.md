# ADR-007 - FK Naming explícito en modelos ORM

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

Los modelos ORM de SQLAlchemy usaban `ForeignKey("TABLE.id")` sin nombre explícito. El `naming_convention` de `Base` genera nombres con mayusculas (ej. `fk_LIN_IDENTITY_USER_role_id_REF_IDENTITY_ROLE`), pero las migraciones Alembic usan minusculas (ej. `fk_lin_identity_user_role_id_ref_identity_role`). Esta discrepancia causa que `alembic revision --autogenerate` detecte drift falso y genere migraciones innecesarias para drop/recreate constraints.

## Decision

Todo modelo ORM debera declarar `name=` explicito en cada `ForeignKeyConstraint` para que los nombres coincidan exactamente con los definidos en las migraciones Alembic.

```python
# Antes (sin nombre explicito)
role_id: Mapped[UUID] = mapped_column(ForeignKey("REF_IDENTITY_ROLE.id"))

# Despues (con nombre explicito)
role_id: Mapped[UUID] = mapped_column(ForeignKey("REF_IDENTITY_ROLE.id", name="fk_lin_identity_user_role_id_ref_identity_role"))
```

## Alternativas consideradas

### Eliminar naming_convention de Base

Rechazada porque la convencion sigue siendo util para pk, ck y uq. El problema es especifico de fk e ix donde los nombres en Alembic no siguen la convencion generada.

### Usar quoted_name en __tablename__

Rechazada porque el problema no esta en los nombres de tablas (que ya funcionan correctamente), sino en los nombres de constraints generados automaticamente.

## Consecuencias

### Positivas

* `alembic revision --autogenerate` ya no detectara drift falso por nombres de constraints.
* Trazabilidad completa: ORM -> Alembic -> DB coinciden en todos los identificadores.
* Nuevo patron establecido: todo modelo futuro debera seguir esta practica.

### Negativas

* Verbosidad adicional en los modelos (un `name=` por cada ForeignKey).
* Riesgo de divergencia si se modifica una migracion sin actualizar el modelo ORM.

## Archivos afectados

* `backend/src/app/modules/identity/infrastructure/persistence/models.py` (4 FKs)
* `backend/src/app/modules/learning/infrastructure/persistence/models.py` (7 FKs)
* `backend/src/app/modules/assessment/infrastructure/persistence/models.py` (4 FKs)

## Verificacion

* 55 tests backend pasaron sin cambios.
* Todos los nombres de FK en ORM coinciden exactamente con los de las 7 migraciones Alembic.
