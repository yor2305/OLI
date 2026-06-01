# OpenCode Learning Intelligence (OLI)

# 14_QUALITY_GATES.md

## Quality Gates Framework

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Sistema de Validación y Control de Calidad

---

# 1. PROPÓSITO

Este documento define los puntos de control obligatorios que OpenCode deberá superar antes de avanzar entre fases del proyecto.

Los Quality Gates tienen como objetivo:

* Evitar errores tempranos.
* Reducir deuda técnica.
* Preservar la arquitectura.
* Mantener alineación con la visión.
* Detectar desviaciones antes de que escalen.

Ninguna implementación deberá considerarse finalizada si no supera los Quality Gates correspondientes.

---

# 2. PRINCIPIO FUNDAMENTAL

OpenCode deberá asumir:

```text
La ausencia de errores visibles NO implica calidad.
```

La calidad debe verificarse.

Nunca asumirse.

---

# 3. GATE 0 — COMPRENSIÓN

Objetivo:

Validar que el problema fue comprendido.

Preguntas obligatorias:

□ ¿Comprendo el objetivo?

□ ¿Comprendo el alcance?

□ ¿Comprendo el dominio afectado?

□ ¿Comprendo la necesidad real del usuario?

□ ¿Estoy resolviendo la causa raíz?

Resultado:

PASS / FAIL

---

# 4. GATE 1 — ALINEACIÓN CON PRODUCTO

Objetivo:

Validar alineación con OLI.

Preguntas:

□ ¿Aporta valor al estudiante?

□ ¿Contribuye al aprendizaje?

□ ¿Respeta Product Vision?

□ ¿Respeta System Objectives?

□ ¿No es una funcionalidad innecesaria?

Resultado:

PASS / FAIL

---

# 5. GATE 2 — VALIDACIÓN DE DOMINIO

Objetivo:

Garantizar coherencia con el negocio.

Preguntas:

□ ¿El cambio pertenece al dominio correcto?

□ ¿Respeta Bounded Contexts?

□ ¿Respeta Lenguaje Ubicuo?

□ ¿Existe trazabilidad con Event Storming?

□ ¿Existe justificación funcional?

Resultado:

PASS / FAIL

---

# 6. GATE 3 — VALIDACIÓN ARQUITECTÓNICA

Objetivo:

Proteger la arquitectura oficial.

Preguntas:

□ ¿Respeta Architecture Overview?

□ ¿Respeta ADRs existentes?

□ ¿Evita Architecture Drift?

□ ¿Mantiene separación de responsabilidades?

□ ¿Mantiene modularidad?

Resultado:

PASS / FAIL

---

# 7. GATE 4 — SIMPLICIDAD

Objetivo:

Evitar sobreingeniería.

Preguntas:

□ ¿Existe una solución más simple?

□ ¿Aplica KISS?

□ ¿Aplica YAGNI?

□ ¿Evita complejidad innecesaria?

□ ¿La solución es entendible?

Resultado:

PASS / FAIL

---

# 8. GATE 5 — DISEÑO

Objetivo:

Validar diseño técnico.

Preguntas:

□ ¿Se evaluaron alternativas?

□ ¿Se justificó la solución elegida?

□ ¿Los patrones utilizados están justificados?

□ ¿Se minimiza el acoplamiento?

□ ¿Se preserva cohesión?

Resultado:

PASS / FAIL

---

# 9. GATE 6 — CALIDAD DE IMPLEMENTACIÓN

Objetivo:

Garantizar calidad del código.

Preguntas:

□ ¿Respeta Clean Code Light?

□ ¿Respeta SOLID pragmático?

□ ¿Evita duplicación innecesaria?

□ ¿Mantiene legibilidad?

□ ¿Mantiene mantenibilidad?

Resultado:

PASS / FAIL

---

# 10. GATE 7 — DRIFT CONTROL

Objetivo:

Detectar desviaciones.

Preguntas:

□ No existe Scope Drift.

□ No existe Architecture Drift.

□ No existe Code Drift.

□ No existe Config Drift.

□ No existe Data Drift.

□ No existe Security Drift.

□ No existe Test Drift.

Resultado:

PASS / FAIL

---

# 11. GATE 8 — FAILURE FIRST

Objetivo:

Validar resiliencia.

Preguntas:

□ ¿Qué ocurre si falla?

□ ¿Existe logging?

□ ¿Existe recuperación?

□ ¿Existe observabilidad?

□ ¿Existe diagnóstico?

Resultado:

PASS / FAIL

---

# 12. GATE 9 — TESTING

Objetivo:

Garantizar funcionamiento.

Preguntas:

□ ¿Existe prueba unitaria?

□ ¿Existe prueba de integración?

□ ¿Existe validación funcional?

□ ¿Existe cobertura de escenarios críticos?

□ ¿Existe evidencia de prueba?

Resultado:

PASS / FAIL

---

# 13. GATE 10 — OPERABILIDAD

Objetivo:

Garantizar operación real.

Preguntas:

□ ¿Puede monitorearse?

□ ¿Puede auditarse?

□ ¿Puede mantenerse?

□ ¿Puede escalarse?

□ ¿Puede diagnosticarse?

Resultado:

PASS / FAIL

---

# 14. GATE 11 — DOCUMENTACIÓN

Objetivo:

Mantener trazabilidad.

Preguntas:

□ ¿Project State fue actualizado?

□ ¿ADR fue actualizado?

□ ¿CHANGELOG fue actualizado?

□ ¿Documentación afectada fue actualizada?

□ ¿La trazabilidad permanece intacta?

Resultado:

PASS / FAIL

---

# 15. GATE 12 — CONTINUIDAD Y TRAZABILIDAD

Objetivo:

Garantizar que el conocimiento del proyecto no se pierda entre sesiones, desarrolladores, agentes o cambios futuros.

Preguntas:

□ ¿PROJECT_STATE fue actualizado?

□ ¿La fase actual sigue siendo correcta?

□ ¿El siguiente paso quedó documentado?

□ ¿Los riesgos actuales fueron actualizados?

□ ¿Las decisiones pendientes fueron registradas?

□ ¿La continuidad del proyecto permanece intacta?

Resultado:

PASS / FAIL
---

# 16. GATE 13 — VERSIONADO Y GESTIÓN DEL CAMBIO

Objetivo:

Garantizar trazabilidad completa de las modificaciones realizadas.

Preguntas:

□ ¿Existe commit descriptivo?

□ ¿El commit sigue la convención oficial?

□ ¿La documentación afectada fue actualizada?

□ ¿Existe ADR si la decisión afecta arquitectura?

□ ¿Existe evidencia del cambio realizado?

□ ¿La trazabilidad permanece intacta?

Resultado:

PASS / FAIL
---

# 15. GATE FINAL — APROBACIÓN OLI

Un cambio únicamente podrá considerarse aprobado cuando:

```text
Gate 0  = PASS
Gate 1  = PASS
Gate 2  = PASS
Gate 3  = PASS
Gate 4  = PASS
Gate 5  = PASS
Gate 6  = PASS
Gate 7  = PASS
Gate 8  = PASS
Gate 9  = PASS
Gate 10 = PASS
Gate 11 = PASS
Gate 12 = PASS
Gate 13 = PASS

----

# 16. MATRIZ DE SEVERIDAD

## Crítica

Bloquea implementación.

Ejemplos:

* Violación arquitectónica.
* Riesgo de seguridad.
* Scope Drift grave.

Acción:

STOP.

---

## Alta

Debe corregirse antes de continuar.

---

## Media

Puede continuar con seguimiento.

---

## Baja

Registrar para mejora futura.

---

# 17. CHECKLIST DE CIERRE

Antes de finalizar cualquier tarea:

□ Problema comprendido.

□ Arquitectura validada.

□ Dominio validado.

□ Riesgos evaluados.

□ Patrones justificados.

□ Pruebas ejecutadas.

□ Observabilidad considerada.

□ Documentación actualizada.

□ Drift controlado.

□ Calidad aprobada.

□ PROJECT_STATE actualizado.

□ Commit descriptivo generado.

□ ADR actualizado (si aplica).

□ Documentación afectada actualizada.

□ Trazabilidad preservada.

---

# 18. DEFINICIÓN DE ÉXITO

OLI considerará una implementación exitosa cuando:

* Funcione correctamente.
* Sea entendible.
* Sea mantenible.
* Sea auditable.
* Sea resiliente.
* Sea escalable.
* Preserve la arquitectura.
* Preserve la visión del producto.

Principio final:

```text
No avanzar porque se puede.

Avanzar únicamente cuando la calidad lo permita.

# REGLA GLOBAL DE APROBACIÓN

Una tarea únicamente podrá considerarse COMPLETADA cuando:

□ PROJECT_STATE haya sido actualizado.

□ Todos los Quality Gates aplicables hayan sido aprobados.

□ Exista un commit descriptivo siguiendo la convención oficial.

Si cualquiera de estas condiciones falla:

Resultado Final = FAIL