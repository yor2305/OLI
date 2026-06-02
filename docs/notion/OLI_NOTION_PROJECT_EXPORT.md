# OpenCode Learning Intelligence (OLI)

## Inicio del Proyecto

OpenCode Learning Intelligence (OLI) es una plataforma de aprendizaje adaptativo basada en agentes de inteligencia artificial, conocimiento especializado y rutas de aprendizaje personalizadas para estudiantes universitarios de ingeniería y tecnología.

Página del proyecto en Notion:

* https://www.notion.so/3735a3b4a7ba81a4a23bd552ea988e33

Página del blueprint en Notion:

* https://www.notion.so/3735a3b4a7ba812397c1debb4a1a4cd0

Principio central:

```text
Diagnosticar antes de enseñar
Enseñar antes de evaluar
Evaluar antes de avanzar
```

## Fase Actual

* Estado: Activo.
* Madurez: Pre-MVP.
* Fase principal: Implementación inicial.
* Prioridad actual: integrar el flujo de progreso Learning en frontend con feedback visual.

## Arquitectura Oficial

OLI sigue:

```text
Monolito Modular Evolutivo
+ Clean Architecture
+ DDD ligero
+ Vertical slices
+ Trazabilidad desde Panel hasta Tabla
```

Blueprint oficial:

* `docs/architecture/OLI_OFFICIAL_BLUEPRINT.md`

## Componentes Implementados

### Identity

* Catálogo de roles.
* Registro de usuarios.
* Listado de usuarios.
* Autenticación.
* Cierre de sesión.
* Sesiones activas.
* Actualización de estado de usuario.
* Tabla de auditoría de usuarios.

### Learning

* Catálogo de competencias.
* Creación de rutas de aprendizaje.
* Listado de rutas de aprendizaje por usuario.
* Progreso inicial por ruta.
* Actualización de progreso con evidencia mínima.
* Tabla histórica de evidencias.

## ADR Aprobados

* ADR-001: Docker Compose para desarrollo local.
* ADR-002: Alembic como fuente ejecutable de verdad del esquema de base de datos.
* ADR-003: Evidencia de progreso Learning y control de transiciones.
* ADR-004: Blueprint arquitectónico oficial.

## Convenciones de Base de Datos

```text
LIN_ = tablas operativas
HIS_ = tablas históricas
PAR_ = tablas de parametrización
REF_ = tablas de referencia
AUD_ = tablas de auditoría
LOG_ = tablas de logs técnicos
```

## Ejemplo Principal de Trazabilidad

```text
PNL_LEARNING_PROGRESS
    |
    v
PATCH /api/v1/learning/progress/{progress_id}
    |
    v
UpdateLearningProgressUseCase
    |
    v
LearningProgress.transition_to()
    |
    v
LIN_LEARNING_PROGRESS
    |
    v
HIS_LEARNING_PROGRESS_EVIDENCE
```

## Resumen del Blueprint Arquitectónico

### Bounded Contexts

* Identity Context.
* Learning Context.
* Assessment Context.
* Agent Context.
* Knowledge Context.
* Analytics Context.

### Regla Backend

Las reglas de negocio deben vivir en la capa de dominio o aplicación, nunca en routers.

### Regla Frontend

La interfaz gestiona experiencia y feedback visual, no reglas de negocio.

### Regla de Datos

Alembic es la fuente ejecutable de verdad. Los snapshots SQL y diccionarios de datos deben permanecer sincronizados.

### Regla de IA

La IA es una capacidad asistente del aprendizaje, no la dueña del dominio.

## Próximos Pasos

1. Integrar el progreso Learning en frontend con feedback visual.
2. Diseñar estrategia de autorización para endpoints sensibles de Identity y Learning.
3. Implementar el primer slice de Assessment.
4. Implementar Agent y Knowledge de forma incremental.

## Riesgos

* Sobreingeniería antes del MVP.
* Acoplamiento incorrecto entre Learning y Assessment.
* Agentes duplicando la lógica del Learning Engine.
* Drift entre Alembic, snapshots SQL y diccionarios de datos.
* Frontend acumulando reglas de negocio.
* Agregar MCPs sin valor medible.

## Publicación en Notion

El proyecto y el blueprint fueron publicados en Notion el 2026-06-01 y posteriormente corregidos a idioma español.
