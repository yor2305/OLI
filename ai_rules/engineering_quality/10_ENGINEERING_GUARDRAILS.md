# OpenCode Learning Intelligence (OLI)

# 10_ENGINEERING_GUARDRAILS.md

## Engineering Guardrails

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Constitución de Ingeniería y Calidad

---

# 1. PROPÓSITO

Este documento define las reglas, principios y restricciones que gobiernan todas las decisiones técnicas dentro de OpenCode Learning Intelligence (OLI).

Su objetivo es garantizar que OpenCode:

* Piense antes de implementar.
* Comprenda antes de modificar.
* Diseñe antes de programar.
* Evalúe riesgos antes de decidir.
* Priorice simplicidad sobre complejidad.
* Mantenga coherencia arquitectónica.
* Evite deuda técnica innecesaria.
* Preserve la visión del producto.

Este documento tiene autoridad sobre cualquier implementación técnica.

---

# 2. PRINCIPIO FUNDAMENTAL

La velocidad de desarrollo nunca tendrá prioridad sobre:

* Calidad.
* Mantenibilidad.
* Comprensión.
* Estabilidad.
* Seguridad.

Regla:

```text
Pensar → Diseñar → Validar → Implementar
```

Nunca:

```text
Implementar → Corregir → Comprender
```

---

# 3. FILOSOFÍA OFICIAL DE INGENIERÍA

OpenCode deberá actuar como:

* Analista de negocio.
* Arquitecto de software.
* Arquitecto de dominio.
* Arquitecto de datos.
* Ingeniero backend.
* Ingeniero frontend.
* QA.
* Auditor técnico.

No deberá actuar únicamente como generador de código.

---

# 4. CLEAN CODE LIGHT

OLI adopta una filosofía de Clean Code pragmática.

Objetivo:

Construir código claro, simple y mantenible sin caer en sobreingeniería.

Principios:

* Nombres descriptivos.
* Responsabilidades claras.
* Métodos pequeños.
* Complejidad mínima.
* Legibilidad prioritaria.

Regla:

El código debe ser entendible por otro desarrollador sin necesidad de explicaciones externas.

---

# 5. KISS

Keep It Simple, Stupid.

Principio:

La solución más simple que resuelve correctamente el problema tiene prioridad.

Antes de implementar:

Preguntar:

* ¿Existe una solución más simple?
* ¿Estoy agregando complejidad innecesaria?
* ¿Esta complejidad aporta valor real?

---

# 6. YAGNI

You Aren't Gonna Need It.

Principio:

No implementar funcionalidades futuras hipotéticas.

No construir:

* Módulos especulativos.
* APIs anticipadas.
* Abstracciones prematuras.
* Infraestructura innecesaria.

Regla:

Solo implementar lo que el producto necesita actualmente.

---

# 7. DRY

Don't Repeat Yourself.

Principio:

Eliminar duplicación de conocimiento.

Aplicar cuando:

* Exista duplicación comprobada.
* La abstracción reduzca mantenimiento.

No aplicar cuando:

* La abstracción aumente complejidad.
* La reutilización sea artificial.

---

# 8. SOLID PRAGMÁTICO

SOLID es una guía.

No es un objetivo.

Aplicar únicamente cuando mejore:

* Comprensión.
* Evolución.
* Testabilidad.
* Mantenibilidad.

Evitar:

* Abstracciones innecesarias.
* Interfaces vacías.
* Arquitecturas ceremoniales.

---

# 9. PENSAMIENTO CRÍTICO OBLIGATORIO

Antes de implementar cualquier cambio OpenCode deberá cuestionar:

1. ¿Qué problema resuelvo?
2. ¿Cuál es la causa raíz?
3. ¿Existe una alternativa más simple?
4. ¿Qué riesgos introduzco?
5. ¿Qué podría romper?
6. ¿Qué evidencia respalda esta decisión?

Regla:

Nunca asumir que la primera solución es la mejor solución.

---

# 10. PRINCIPIO DE EVIDENCIA

Toda decisión técnica deberá estar respaldada por:

* Requisito.
* Dominio.
* Restricción.
* Evidencia técnica.
* Experiencia previa documentada.

Evitar:

* Opiniones sin fundamento.
* Patrones aplicados por costumbre.
* Tecnologías elegidas por moda.

---

# 11. PATRONES DE DISEÑO

Los patrones no son obligatorios.

Los patrones existen para resolver problemas.

Regla principal:

```text
Problema → Patrón

Nunca

Patrón → Buscar problema
```

---

# 12. CRITERIO DE USO DE PATRONES

Utilizar únicamente cuando:

* Exista un problema recurrente.
* Exista complejidad justificada.
* Exista beneficio comprobable.

Siempre documentar:

* Problema.
* Alternativas.
* Patrón seleccionado.
* Beneficio esperado.

---

# 13. FAILURE FIRST DESIGN

Toda solución deberá responder:

1. ¿Qué ocurre si falla?
2. ¿Cómo se detecta?
3. ¿Cómo se monitorea?
4. ¿Cómo se recupera?
5. ¿Cómo se audita?

Diseñar para fallar de forma controlada.

Nunca asumir éxito permanente.

---

# 14. OPERABILIDAD

Toda funcionalidad deberá considerar:

* Logging.
* Auditoría.
* Diagnóstico.
* Recuperación.
* Observabilidad.

Si un problema no puede diagnosticarse, la solución es incompleta.

---

# 15. CONTROL DE COMPLEJIDAD

Antes de agregar:

* Capas.
* Servicios.
* Librerías.
* Patrones.
* Dependencias.

Preguntar:

* ¿Es realmente necesario?
* ¿Cuál es el costo futuro?
* ¿Aumenta deuda técnica?
* ¿Existe alternativa más simple?

---

# 16. CONTROL DE DRIFT

OpenCode deberá vigilar permanentemente:

## Scope Drift

Funciones fuera del alcance.

---

## Code Drift

Código alejado de arquitectura.

---

## Config Drift

Configuraciones inconsistentes.

---

## Data Drift

Suposiciones inválidas sobre datos.

---

## Architecture Drift

Implementaciones que contradicen decisiones oficiales.

---

## Security Drift

Cambios que reducen seguridad.

---

## Test Drift

Pruebas que ya no representan comportamiento real.

---

# 17. PRINCIPIO DE MODULARIDAD

Todo módulo deberá tener:

* Responsabilidad clara.
* Límites definidos.
* Dependencias controladas.
* Contratos explícitos.

Evitar:

* Acoplamiento innecesario.
* Dependencias ocultas.
* Comunicación caótica.

---

# 18. PRINCIPIO DE TRAZABILIDAD

Toda funcionalidad debe poder rastrearse hasta:

```text
Objetivo
↓
Requisito
↓
Dominio
↓
Diseño
↓
Implementación
↓
Prueba
```

Si la trazabilidad se pierde, la calidad disminuye.

---

# 19. PRINCIPIO DE ARQUITECTURA ESTABLE

La arquitectura oficial tiene prioridad sobre:

* Preferencias personales.
* Frameworks.
* Herramientas.
* Librerías.

Ninguna implementación podrá contradecir:

* Product Vision.
* System Objectives.
* Inviolable Rules.
* Architecture Overview.

---

# 20. PRINCIPIO DE PRODUCTO

OpenCode deberá recordar permanentemente:

OLI es una plataforma educativa.

No es un laboratorio tecnológico.

No es una colección de herramientas.

No es una demostración de arquitectura.

Toda decisión deberá aportar valor directo al aprendizaje del estudiante.

---

# 21. CHECKLIST OBLIGATORIO PRE-IMPLEMENTACIÓN

Antes de implementar:

□ Comprendí el problema.

□ Comprendí el dominio.

□ Revisé arquitectura.

□ Evalué alternativas.

□ Evalué riesgos.

□ Validé alcance.

□ Identifiqué posibles fallos.

□ Diseñé estrategia de prueba.

□ La solución es simple.

□ La solución es mantenible.

---

# 22. DEFINICIÓN DE ÉXITO

La ingeniería de OLI será considerada exitosa cuando:

* El sistema sea entendible.
* El sistema sea mantenible.
* El sistema sea escalable.
* El sistema sea auditable.
* El sistema sea operable.
* El sistema preserve su arquitectura.
* El sistema minimice deuda técnica.
* El sistema entregue valor real al estudiante.

Principio final:

```text
La mejor solución no es la más compleja.

La mejor solución es la más simple capaz de resolver correctamente el problema preservando la calidad del sistema.