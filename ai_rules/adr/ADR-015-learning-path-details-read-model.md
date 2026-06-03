# ADR-015 - Detalle de ruta Learning como read model de aplicacion

## Estado

Aprobado

## Fecha

2026-06-02

## Contexto

El dashboard estudiantil necesita mostrar progreso por competencia en el orden real de la ruta de aprendizaje.

Antes, el frontend consultaba progreso por ruta y luego resolvia nombres de competencias desde el catalogo global. Eso obligaba a la UI a derivar informacion de dominio y podia generar inconsistencias de orden, mayor trabajo en cliente y mas acoplamiento visual con datos internos.

El modelo de dominio define la relacion:

```text
RutaAprendizaje -> Competencias -> ProgresoAprendizaje
```

Esta composicion pertenece al bounded context Learning y debe exponerse como contrato de lectura coherente.

## Decision

Crear el endpoint:

```text
GET /api/v1/learning/paths/{path_id}/details
```

El endpoint devuelve:

* Datos basicos de la ruta.
* Competencias ordenadas por `sequence_order`.
* Estado de progreso y evidencias por competencia.

La composicion se implementa en `GetLearningPathDetailsUseCase`, usando repositorios existentes de Learning.

No se crea tabla nueva porque la informacion ya existe en:

* `LIN_LEARNING_PATH`
* `LIN_LEARNING_PATH_COMPETENCE`
* `LIN_LEARNING_PROGRESS`
* `REF_LEARNING_COMPETENCE`

## Alternativas evaluadas

### Mantener calculo en frontend

Ventaja: menos cambio backend.

Desventaja: duplica derivacion de dominio en Presentation Layer y aumenta riesgo de drift.

Decision: descartada.

### Crear tabla materializada de detalle de ruta

Ventaja: lectura potencialmente mas rapida en alto volumen.

Desventaja: persistencia prematura, sincronizacion y complejidad innecesaria para Pre-MVP.

Decision: descartada.

### Crear read model de aplicacion sin nueva tabla

Ventaja: centraliza composicion en backend, respeta Clean Architecture y reduce trabajo del frontend.

Desventaja: requiere una consulta compuesta simple en Application Layer.

Decision: seleccionada.

## Consecuencias

* El frontend consume un contrato mas rico y ordenado.
* Se reduce la necesidad de cruzar progreso con catalogo global en la UI.
* Se mantiene el bounded context Learning como dueño de la composicion ruta -> competencia -> progreso.
* No se introduce persistencia adicional.

## Riesgos

* El caso de uso actual resuelve competencias individualmente; en alto volumen podria optimizarse con una consulta join especifica.
* El endpoint debe mantener autorizacion por propietario o roles `ADMIN`/`TEACHER`.

## Quality Gates

* Gate 2 Dominio: PASS, pertenece a Learning Domain.
* Gate 3 Arquitectura: PASS, composicion en Application Layer.
* Gate 4 Simplicidad: PASS, no se crea tabla nueva.
* Gate 7 Drift Control: PASS, reduce logica derivada en frontend.
