# ADR-003 - Evidencia minima para actualizacion de progreso Learning

## Estado

Aprobado

## Fecha

2026-06-01

## Contexto

El dominio Learning ya permite crear rutas de aprendizaje y progreso inicial por competencia. El siguiente avance requiere actualizar el progreso del estudiante sin romper la regla pedagogica central de OLI: el progreso debe basarse en evidencia real y no solo en haber visto contenido.

## Decision

La actualizacion de progreso se implementara dentro del modulo `learning` con estas reglas:

1. La validacion de transiciones pertenece al dominio `LearningProgress`.
2. La orquestacion pertenece a un caso de uso de Application Layer.
3. El router solo valida entrada, invoca el caso de uso y traduce errores a HTTP.
4. Cada cambio de progreso registrara evidencia minima en una tabla historica `HIS_LEARNING_PROGRESS_EVIDENCE`.
5. Se usara flujo sincrono y transaccional con SQLAlchemy; no se incorporan eventos ni colas en este slice.

## Transiciones iniciales permitidas

```text
NOT_STARTED -> IN_PROGRESS
IN_PROGRESS -> IN_REINFORCEMENT
IN_PROGRESS -> MASTERED
IN_REINFORCEMENT -> IN_PROGRESS
IN_REINFORCEMENT -> MASTERED
MASTERED -> IN_REINFORCEMENT
```

No se permite `NOT_STARTED -> MASTERED` porque omite evidencia progresiva del aprendizaje.

## Alternativas consideradas

### Actualizar progreso directamente desde el router

Rechazada porque mezcla presentacion con reglas de negocio y viola Clean Architecture.

### Crear un motor de reglas avanzado

Rechazada por sobreingenieria para la fase Pre-MVP.

### Usar eventos de dominio asincronos

Diferida hasta que existan multiples consumidores reales de eventos de progreso.

## Consecuencias

Positivas:

* Mantiene la logica de negocio fuera de routers e infraestructura.
* Preserva trazabilidad de evidencias.
* Refuerza la orientacion pedagogica del progreso.
* Permite evolucionar hacia Assessment sin acoplarlo prematuramente.

Negativas:

* Agrega una tabla historica adicional que debe mantenerse sincronizada entre Alembic, snapshot SQL y diccionario de datos.
* La evidencia inicial es minima y no reemplaza una evaluacion formal del dominio Assessment.

## Impacto arquitectonico

* Dominio afectado: Learning Domain.
* Bounded context afectado: Learning.
* Base de datos: nueva tabla historica `HIS_LEARNING_PROGRESS_EVIDENCE`.
* No modifica el estilo arquitectonico oficial.

## Revision futura

Revisar cuando se implemente Assessment para decidir si las evidencias deben vincularse directamente con evaluaciones, respuestas o resultados.
