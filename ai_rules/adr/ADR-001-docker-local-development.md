# ADR-001 - Docker Compose para desarrollo local

## Estado

Aprobado

## Fecha

2026-05-31

## Contexto

OLI ya dispone de:

* Backend base con FastAPI.
* Persistencia inicial con SQLAlchemy y Alembic.
* Frontend base con React y Vite.
* Esquema inicial del dominio Identity sobre PostgreSQL.

La siguiente necesidad operativa es ejecutar el sistema contra una instancia PostgreSQL real bajo un entorno reproducible, evitando drift de configuración entre sesiones y colaboradores.

## Decisión

Adoptar `Docker Compose` para el entorno local de desarrollo con tres servicios iniciales:

* `postgres`
* `backend`
* `frontend`

No incluir `nginx` en esta etapa.

## Justificación

Esta decisión:

* reduce drift de configuración,
* mejora reproducibilidad local,
* facilita validación real de migraciones y persistencia,
* mantiene el alcance mínimo necesario para la fase actual.

## Alternativas consideradas

### Ejecutar todo nativamente en local

Ventajas:

* menor esfuerzo inmediato,
* menor configuración inicial.

Desventajas:

* mayor drift de entorno,
* onboarding menos consistente,
* menor trazabilidad operativa.

### Introducir también nginx desde ahora

Ventajas:

* prepara una topología más cercana a producción.

Desventajas:

* aumenta complejidad prematuramente,
* no aporta valor suficiente para la fase actual,
* contradice KISS y YAGNI.

## Consecuencias

Positivas:

* entorno local reproducible,
* base adecuada para integración funcional temprana,
* menor acoplamiento con instalaciones manuales.

Negativas:

* añade mantenimiento de imágenes y compose,
* exige validación del flujo de variables y puertos.

## Impacto arquitectónico

* Sin impacto en el dominio.
* Impacto controlado en infraestructura local.
* Sin cambio en el estilo oficial de monolito modular evolutivo.

## Revisión futura

Reevaluar la introducción de `nginx` cuando exista:

* autenticación funcional,
* rutas frontend reales,
* necesidad de proxy reverso o serving optimizado.
