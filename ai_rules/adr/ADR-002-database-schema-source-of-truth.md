# ADR-002 - Fuente de verdad del esquema de base de datos

## Estado

Aprobado

## Fecha

2026-06-01

## Contexto

OLI mantiene dos artefactos relacionados con el modelo físico de base de datos:

* Migraciones Alembic bajo `backend/alembic/versions/`.
* Scripts documentales bajo `database/schema/`.

Durante la implementación inicial de Identity se detectó riesgo de Data Drift entre ambos artefactos, especialmente en nombres de índices, constraints y relaciones de auditoría.

## Decisión

Alembic será la fuente ejecutable de verdad para la evolución física de la base de datos.

Los scripts bajo `database/schema/` funcionarán como snapshot documental sincronizado del estado esperado del esquema, pero no reemplazarán las migraciones Alembic.

## Justificación

Esta decisión:

* reduce Data Drift,
* preserva trazabilidad de cambios,
* permite despliegues reproducibles,
* mantiene compatibilidad con SQLAlchemy,
* evita ejecutar scripts manuales divergentes en ambientes distintos.

## Alternativas consideradas

### Usar SQL manual como fuente principal

Ventajas:

* control explícito total sobre DDL,
* lectura directa para administradores de base de datos.

Desventajas:

* mayor riesgo de drift frente a modelos SQLAlchemy,
* despliegues menos automatizados,
* duplicación de control de versiones.

### Usar solo autogeneración Alembic sin snapshots SQL

Ventajas:

* menor duplicación documental,
* flujo técnico más simple.

Desventajas:

* menor claridad para revisión arquitectónica de datos,
* menor utilidad para diccionario físico y auditorías manuales.

## Consecuencias

Positivas:

* Alembic controla el orden real de cambios.
* `database/schema/` conserva visibilidad documental del diseño físico.
* Las revisiones pueden comparar migraciones, modelos y snapshot SQL.

Negativas:

* cada cambio físico deberá mantener sincronizado el snapshot SQL.
* se requiere disciplina de revisión para evitar divergencias.

## Reglas operativas

1. Toda nueva tabla, índice o constraint deberá tener migración Alembic.
2. Todo cambio físico relevante deberá actualizar el snapshot en `database/schema/`.
3. El diccionario de datos deberá actualizarse cuando cambien campos, relaciones o propósito funcional.
4. Si existe divergencia, Alembic prevalece como fuente ejecutable y el snapshot debe corregirse.

## Impacto arquitectónico

* Impacta la capa de base de datos e infraestructura.
* No modifica el dominio funcional.
* Refuerza Drift Control y reproducibilidad operativa.

## Revisión futura

Reevaluar cuando OLI incorpore múltiples ambientes de despliegue o pipelines CI/CD con validación automática de migraciones.
