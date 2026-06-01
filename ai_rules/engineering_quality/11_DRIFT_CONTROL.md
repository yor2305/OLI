# OpenCode Learning Intelligence (OLI)

# 11_DRIFT_CONTROL.md

## Drift Control Framework

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Sistema de Control de Desviaciones

---

# 1. PROPÓSITO

Este documento define el sistema oficial para detectar, prevenir y corregir desviaciones dentro del proyecto OLI.

El objetivo es garantizar que el sistema evolucione sin perder coherencia técnica, funcional y arquitectónica.

---

# 2. DEFINICIÓN DE DRIFT

Drift es cualquier desviación progresiva entre:

* La visión original.
* La arquitectura aprobada.
* El dominio definido.
* Los requisitos reales.
* La implementación actual.

---

# 3. TIPOS DE DRIFT

## Scope Drift

Aparición de funcionalidades no planificadas.

Señales:

* Funciones no solicitadas.
* Requisitos implícitos no validados.
* Crecimiento descontrolado del alcance.

Pregunta obligatoria:

¿Esta funcionalidad aporta valor directo al objetivo actual del producto?

---

## Architecture Drift

La implementación comienza a contradecir la arquitectura oficial.

Señales:

* Dependencias prohibidas.
* Violación de capas.
* Acoplamiento creciente.

Pregunta:

¿Esto respeta Architecture Overview y ADRs?

---

## Code Drift

El código deja de representar la intención original.

Señales:

* Métodos gigantes.
* Lógica duplicada.
* Complejidad creciente.

Pregunta:

¿El código sigue siendo entendible y mantenible?

---

## Config Drift

Entornos inconsistentes.

Señales:

* Funciona en local pero no en producción.
* Variables diferentes entre ambientes.

Pregunta:

¿La configuración es reproducible?

---

## Data Drift

Los datos reales ya no coinciden con los supuestos.

Señales:

* Consultas degradadas.
* Datos incompletos.
* Comportamientos inesperados.

Pregunta:

¿Seguimos validando con datos reales?

---

## Security Drift

Pérdida progresiva de controles de seguridad.

Pregunta:

¿Este cambio reduce el nivel de protección existente?

---

## Test Drift

Las pruebas ya no representan el comportamiento real.

Pregunta:

¿Las pruebas siguen validando lo importante?

---

# 4. AUDITORÍA OBLIGATORIA

Antes de aceptar cambios:

□ No introduce Scope Drift.

□ No introduce Architecture Drift.

□ No introduce Code Drift.

□ No introduce Config Drift.

□ No introduce Data Drift.

□ No introduce Security Drift.

□ No introduce Test Drift.

---

# 5. DEFINICIÓN DE ÉXITO

La evolución del sistema deberá producir:

Más funcionalidad.

Más calidad.

Más claridad.

Sin aumentar desproporcionadamente la complejidad.