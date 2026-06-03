# ADR-009 - Contrato compartido para Assessment y Learning

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

Assessment sincronizaba progreso importando directamente casos de uso, repositorios y enums internos de Learning. Esto generaba acoplamiento entre bounded contexts.

## Decision

Crear `shared/contracts/learning.py` con `LearningProgressSyncCommand` y `LearningProgressSyncPort`. Assessment depende solo del contrato compartido. Learning implementa la sincronizacion mediante `LearningProgressSyncService`.

## Alternativas consideradas

### Event bus de dominio

Rechazado para Pre-MVP por complejidad prematura.

### Mantener import directo

Rechazado porque aumenta architecture drift y acoplamiento.

## Consecuencias

* Assessment ya no conoce repositorios ni casos de uso internos de Learning.
* Learning conserva las reglas de transicion en su dominio.
* La composicion de dependencias queda en presentation/composition root actual.

## Verificacion

* `pytest` ejecutado con 55 pruebas exitosas.
