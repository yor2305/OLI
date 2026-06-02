# ADR-005 - Integracion frontend del progreso Learning

## Estado

Aprobado

## Fecha

2026-06-01

## Contexto

El backend del dominio Learning ya permite crear rutas de aprendizaje, consultar progreso por ruta y actualizar progreso con evidencia minima mediante `ADR-003`. El siguiente avance del producto requiere que el estudiante o responsable operativo pueda visualizar y actualizar ese progreso desde el frontend sin duplicar reglas de negocio ni introducir una experiencia desconectada del backend real.

## Decision

El frontend integrara el flujo de progreso Learning como un vertical slice modular dentro de `frontend/src/modules/learning`, consumiendo los endpoints existentes del backend:

```text
GET /api/v1/learning/competences
POST /api/v1/learning/paths
GET /api/v1/learning/users/{user_id}/paths
GET /api/v1/learning/paths/{path_id}/progress
PATCH /api/v1/learning/progress/{progress_id}
```

La pantalla principal del slice sera `PNL_LEARNING_PROGRESS` y mantendra la trazabilidad:

```text
PNL_LEARNING_PROGRESS
↓
PATCH /api/v1/learning/progress/{progress_id}
↓
UpdateLearningProgressUseCase
↓
LearningProgress
↓
LIN_LEARNING_PROGRESS / HIS_LEARNING_PROGRESS_EVIDENCE
```

El frontend solo enviara la intencion de cambio de estado y evidencia minima. La validacion de transiciones seguira perteneciendo al dominio backend `LearningProgress`.

## Alternativas consideradas

### Crear nuevos endpoints especificos para la pantalla

Rechazada porque los contratos existentes ya resuelven el flujo necesario y crear endpoints adicionales agregaria complejidad prematura.

### Replicar reglas de transicion en React

Rechazada porque mezclaria reglas de dominio con presentacion y generaria riesgo de drift entre frontend y backend.

### Esperar a integrar Assessment antes de mostrar progreso

Diferida porque bloquearia el avance incremental del MVP. La evidencia minima actual no reemplaza evaluaciones formales y se mantendra documentada como trazabilidad inicial.

## Consecuencias

Positivas:

* Conecta el producto frontend con datos reales del dominio Learning.
* Mantiene reglas de negocio en backend.
* Conserva trazabilidad Panel -> Endpoint -> Use Case -> Entity -> Table.
* Permite avanzar el MVP sin introducir Assessment prematuramente.

Negativas:

* La pantalla depende de que existan usuarios y competencias previas para crear rutas utiles.
* La evidencia generada desde frontend es manual y todavia no representa una evaluacion formal.

## Impacto arquitectonico

* Dominio afectado: Learning Domain.
* Bounded context afectado: Learning.
* Frontend: nuevo modulo `frontend/src/modules/learning`.
* Backend: sin cambios estructurales ni nuevos endpoints.
* Base de datos: sin nuevas tablas ni migraciones.

## Riesgos

* Duplicar reglas de transicion en UI si se agregan validaciones futuras sin criterio.
* Confundir evidencia manual con evaluacion formal del dominio Assessment.
* Mantener endpoints sensibles sin autorizacion real mientras se consolida el MVP.

## Revision futura

Revisar cuando se implemente autorizacion real y cuando Assessment produzca evidencias formales para progreso de aprendizaje.
