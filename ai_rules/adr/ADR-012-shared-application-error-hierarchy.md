# ADR-012 - Jerarquia compartida de errores de aplicacion

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

Assessment tenia una base propia de errores, mientras Identity y Learning heredaban directamente de `ValueError`.

## Decision

Crear `shared/errors.py` con errores base compartidos: `OLIApplicationError`, `OLINotFoundError`, `OLIConflictError`, `OLIValidationError`, `OLIAuthenticationError` y `OLIAuthorizationError`.

## Alternativas consideradas

### Mantener errores por modulo sin base comun

Rechazada porque dificulta consistencia de manejo y trazabilidad.

## Consecuencias

* Los errores mantienen nombres especificos por modulo.
* La taxonomia comun permite evolucionar handlers globales posteriormente.

## Verificacion

* `pytest` ejecutado con 55 pruebas exitosas.
