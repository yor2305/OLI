# ADR-004 - Blueprint arquitectonico oficial de OLI

## Estado

Aprobado

## Fecha

2026-06-01

## Contexto

OLI ya cuenta con una base operativa inicial: configuracion OpenCode, arquitectura documental, backend FastAPI, frontend React/Vite, PostgreSQL, Docker Compose local, Identity funcional y primeros slices del dominio Learning.

El crecimiento futuro requiere una guia oficial para evitar drift, sobreingenieria, acoplamiento entre dominios y duplicacion de reglas de negocio.

## Decision

Adoptar `docs/architecture/OLI_OFFICIAL_BLUEPRINT.md` como blueprint arquitectonico oficial de crecimiento para OLI.

La decision mantiene:

* Monolito Modular Evolutivo.
* Clean Architecture.
* DDD ligero por bounded context.
* Vertical slices incrementales.
* Separacion estricta entre dominio, aplicacion, presentacion e infraestructura.
* Base de datos con convenciones oficiales `LIN_`, `HIS_`, `PAR_`, `REF_`, `AUD_` y `LOG_`.
* IA como capacidad asistente del aprendizaje, no como duena del dominio.
* Trazabilidad Panel -> Endpoint -> Use Case -> Entity -> Table.

## Alternativas consideradas

### Microservicios tempranos

Rechazada porque aumenta complejidad operacional, despliegue, costos y coordinacion antes de validar el MVP.

### Monolito por capas tecnicas solamente

Rechazada porque diluye los limites del dominio y facilita acoplamiento entre funcionalidades.

### Frontend sin modulos por bounded context

Rechazada porque dificulta escalabilidad funcional y trazabilidad de pantallas.

### Motor IA centralizado desde el inicio

Rechazada porque introduce sobreingenieria y riesgo de duplicar el Core Learning Engine.

## Consecuencias

Positivas:

* Mejora claridad de crecimiento.
* Reduce riesgo de arquitectura accidental.
* Refuerza trazabilidad entre producto, dominio, API, datos y UI.
* Facilita continuidad entre sesiones y agentes.
* Permite incorporar Assessment, Agents, Knowledge y Analytics de forma ordenada.

Negativas:

* Requiere disciplina documental continua.
* Cada cambio relevante debera evaluarse contra el blueprint.
* Puede parecer mas formal en la etapa Pre-MVP, aunque evita deuda estructural temprana.

## Reglas operativas

1. Todo modulo nuevo debera mapearse a un bounded context oficial.
2. Toda funcionalidad relevante debera implementarse como vertical slice.
3. Toda regla de negocio debera residir en dominio o capa de aplicacion.
4. Todo cambio fisico de base de datos debera seguir ADR-002.
5. Toda decision estructural nueva debera registrarse mediante ADR.
6. Toda pantalla funcional debera conservar trazabilidad Panel -> Endpoint -> Use Case -> Entity -> Table.

## Impacto arquitectonico

* Afecta la arquitectura transversal del producto.
* No modifica el estilo arquitectonico oficial.
* No introduce microservicios.
* No cambia el stack tecnologico.
* Formaliza el crecimiento modular ya definido por `04_ARCHITECTURE_OVERVIEW.md` y `05_DOMAIN_MODEL.md`.

## Documento relacionado

* `docs/architecture/OLI_OFFICIAL_BLUEPRINT.md`

## Revision futura

Revisar cuando OLI complete los primeros slices de Assessment, Agents y Knowledge para ajustar integraciones reales y evitar abstracciones especulativas.
