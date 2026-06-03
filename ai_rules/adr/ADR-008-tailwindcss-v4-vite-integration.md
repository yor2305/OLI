# ADR-008 - TailwindCSS v4 con Vite

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

La arquitectura oficial define React, Vite y TailwindCSS para el frontend. El proyecto tenia `tailwindcss` instalado, pero Vite no cargaba el plugin oficial de Tailwind v4 y los estilos vivian en un archivo CSS monolitico.

## Decision

Activar TailwindCSS v4 mediante `@tailwindcss/vite` y `@import "tailwindcss"` en la hoja global. Mantener temporalmente el CSS existente para evitar regresiones visuales y permitir una migracion incremental por componente.

## Alternativas consideradas

### Reescribir toda la UI en una sola iteracion

Rechazada por riesgo alto de regresion visual y funcional.

### Mantener CSS manual sin Tailwind

Rechazada porque contradice el stack oficial.

## Consecuencias

* Tailwind queda operativo para nuevos componentes.
* La deuda de CSS monolitico queda controlada, no eliminada por completo.
* La migracion visual debe continuar de forma incremental.

## Verificacion

* `npm run build` ejecutado correctamente.
