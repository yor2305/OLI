# ADR-013 - Consolidacion de servicios API frontend

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

`authApi.js` e `identityApi.js` duplicaban funciones de usuarios, roles y sesiones.

## Decision

Centralizar las operaciones de Identity en `identity/services/identityApi.js`. `authApi.js` queda como re-export temporal para compatibilidad, sin duplicar implementacion.

## Alternativas consideradas

### Eliminar `authApi.js` inmediatamente

Rechazada para evitar cambios innecesarios en imports futuros o referencias existentes.

## Consecuencias

* Se elimina duplicacion funcional.
* `AuthContext`, Admin y dashboards consumen el mismo servicio.
* Menor riesgo de drift entre clientes frontend.

## Verificacion

* `npm run build` ejecutado correctamente.
