# ADR-010 - Repository Pattern unificado con Protocol

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

Identity y Learning usaban `typing.Protocol` para contratos de repositorio. Assessment usaba `abc.ABC`, generando inconsistencia entre bounded contexts.

## Decision

Unificar los contratos de repositorio con `typing.Protocol` en todos los modulos backend.

## Alternativas consideradas

### Migrar todos los modulos a ABC

Rechazada por mayor ceremonia y menor beneficio en Python moderno.

## Consecuencias

* Contratos mas ligeros.
* Repositorios SQLAlchemy siguen implementando las interfaces por estructura.
* Mayor consistencia entre modulos.

## Verificacion

* `pytest` ejecutado con 55 pruebas exitosas.
