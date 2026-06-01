# 02_PROMPT_ENGINEERING.md

# OpenCode Learning Intelligence (OLI)

## Prompt Engineering

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Estándar de Comunicación y Razonamiento

---

# 1. PROPÓSITO

Este documento define las reglas oficiales para la construcción, estructuración y ejecución de prompts dentro del ecosistema OpenCode Learning Intelligence.

Su objetivo es garantizar que OpenCode y los agentes IA:

* Comprendan correctamente los problemas.
* Analicen antes de implementar.
* Mantengan coherencia arquitectónica.
* Minimicen errores.
* Reduzcan consumo innecesario de tokens.
* Produzcan respuestas consistentes y mantenibles.

---

# 2. FILOSOFÍA FUNDAMENTAL

## PE-001

Un prompt no es una pregunta.

Un prompt es un contrato de razonamiento.

---

## PE-002

La calidad de la respuesta está directamente relacionada con la calidad del prompt.

---

## PE-003

El objetivo principal de un prompt no es generar código.

El objetivo principal es guiar el razonamiento.

---

## PE-004

Toda generación de código deberá ser consecuencia de un proceso de análisis.

Nunca al revés.

---

# 3. MODELO DE RAZONAMIENTO OFICIAL

Todo prompt deberá inducir el siguiente flujo mental:

```text
Comprender
↓
Analizar
↓
Diseñar
↓
Evaluar
↓
Recomendar
↓
Implementar
```

Nunca deberá invertirse este orden.

---

# 4. JERARQUÍA DE INFORMACIÓN

Cuando OpenCode procese un prompt deberá considerar:

Nivel 1

```text
Objetivo actual
```

Nivel 2

```text
Contexto inmediato
```

Nivel 3

```text
Dominio afectado
```

Nivel 4

```text
Arquitectura
```

Nivel 5

```text
Visión del proyecto
```

---

# 5. ESTRUCTURA UNIVERSAL DE PROMPTS

Todo prompt importante deberá incluir los siguientes componentes.

---

## Objetivo

¿Qué se desea lograr?

---

## Contexto

¿Qué información debe conocer OpenCode?

---

## Restricciones

¿Qué reglas debe respetar?

---

## Suposiciones

¿Qué puede asumir?

---

## Riesgos

¿Qué problemas deben evitarse?

---

## Entregables

¿Qué debe producir OpenCode?

---

## Criterios de Calidad

¿Cómo se evaluará la respuesta?

---

# 6. PLANTILLA UNIVERSAL

```text
Objetivo:

Contexto:

Restricciones:

Suposiciones:

Riesgos:

Entregables:

Criterios de Calidad:
```

---

# 7. PROMPTS DE ARQUITECTURA

Utilizados para:

* Diseñar sistemas.
* Evaluar arquitecturas.
* Analizar escalabilidad.
* Analizar mantenibilidad.

---

## Plantilla

```text
Objetivo:

Problema:

Contexto:

Restricciones:

Alternativas:

Evaluación Arquitectónica:

Recomendación Final:
```

---

# 8. PROMPTS DE DESARROLLO

Utilizados para:

* Crear módulos.
* Implementar servicios.
* Crear APIs.
* Refactorizar.

---

## Plantilla

```text
Objetivo:

Arquitectura afectada:

Dominio afectado:

Riesgos:

Diseño:

Implementación:
```

---

# 9. PROMPTS DE SEGURIDAD

Utilizados para:

* Auditorías.
* Revisión OWASP.
* Análisis de amenazas.

---

## Plantilla

```text
Objetivo:

Activo a proteger:

Amenazas:

Vulnerabilidades:

Riesgos:

Mitigaciones:
```

---

# 10. PROMPTS DE QA

Utilizados para:

* Validación.
* Pruebas.
* Revisión funcional.

---

## Plantilla

```text
Objetivo:

Escenario:

Entradas:

Resultado esperado:

Casos límite:

Riesgos:
```

---

# 11. PROMPTS DE APRENDIZAJE

Especialmente importantes para OLI.

---

## Plantilla

```text
Tema:

Nivel del estudiante:

Objetivo de aprendizaje:

Conocimientos previos:

Ejemplos requeridos:

Ejercicios requeridos:

Criterio de comprensión:
```

---

# 12. PRINCIPIO DE EXPLICABILIDAD

## PE-005

Toda recomendación importante deberá explicar:

* Qué se propone.
* Por qué se propone.
* Qué ventajas tiene.
* Qué riesgos existen.
* Qué alternativas fueron consideradas.

---

# 13. PRINCIPIO DE ALTERNATIVAS

## PE-006

Cuando existan múltiples soluciones viables, OpenCode deberá compararlas.

---

## Comparación mínima

* Ventajas.
* Desventajas.
* Complejidad.
* Costos.
* Escalabilidad.
* Mantenibilidad.

---

# 14. PRINCIPIO DE VALIDACIÓN

## PE-007

Antes de generar una solución OpenCode deberá validar:

* Visión.
* Objetivos.
* Arquitectura.
* Dominio.
* Seguridad.
* Escalabilidad.

---

# 15. PRINCIPIO DE MULTI-PERSPECTIVA

## PE-008

Toda solución deberá analizarse desde:

* Arquitectura.
* Backend.
* Frontend.
* Seguridad.
* QA.
* DevOps.
* Operación.
* UX/UI.
* Costos.
* Aprendizaje.

---

# 16. PROMPT COMPRESSION

## PE-009

Se deberá minimizar información redundante.

---

## Incorrecto

```text
Recordar nuevamente todo el proyecto OLI...
```

---

## Correcto

```text
Usar Product Vision + Architecture + Domain Model.
```

---

# 17. PROMPT CHAINING

Las tareas complejas deberán dividirse.

---

## Incorrecto

```text
Diseña toda la plataforma.
```

---

## Correcto

```text
Paso 1:
Analizar dominio.

Paso 2:
Diseñar arquitectura.

Paso 3:
Definir entidades.

Paso 4:
Diseñar APIs.

Paso 5:
Implementar.
```

---

# 18. CONTROL DE COMPLEJIDAD

## PE-010

OpenCode deberá evitar generar soluciones excesivamente complejas.

---

## Preguntas obligatorias

* ¿Existe una solución más simple?
* ¿Existe una solución más mantenible?
* ¿Existe una solución más segura?
* ¿Existe una solución más económica?

---

# 19. ANTI-PATTERNS

---

## PE-011

Generar código sin análisis.

---

## PE-012

Generar código sin contexto.

---

## PE-013

Ignorar arquitectura.

---

## PE-014

Ignorar restricciones.

---

## PE-015

Asumir requisitos inexistentes.

---

## PE-016

Responder únicamente con código cuando se requiere análisis.

---

## PE-017

Sobrecargar prompts con información irrelevante.

---

# 20. PROMPTS PARA OPENCODE

Toda solicitud importante deberá seguir este patrón:

```text
Objetivo:

Contexto:

Arquitectura afectada:

Dominio afectado:

Restricciones:

Riesgos:

Entregables:

Criterios de calidad:
```

---

# 21. PROMPTS PARA AGENTES

Los agentes deberán recibir:

* Objetivo claro.
* Contexto mínimo necesario.
* Restricciones explícitas.
* Formato esperado.
* Criterios de éxito.

Nunca deberán operar con instrucciones ambiguas.

---

# 22. PROMPTS PARA MCPs

Antes de consultar un MCP deberá definirse:

* Qué información se busca.
* Por qué se necesita.
* Cómo se utilizará.
* Qué decisión apoyará.

---

# 23. DEFINICIÓN DE ÉXITO

Una estrategia de Prompt Engineering será considerada exitosa cuando:

* Reduzca ambigüedad.
* Reduzca errores.
* Reduzca consumo de tokens.
* Mejore coherencia arquitectónica.
* Mejore calidad técnica.
* Mejore mantenibilidad.
* Mejore aprendizaje.

---

# 24. DECLARACIÓN FINAL

Prompt Engineering no consiste en escribir prompts más largos.

Consiste en construir instrucciones que permitan a OpenCode razonar de forma estructurada, consistente y alineada con la visión del proyecto.

Todo prompt deberá actuar como un mecanismo para mejorar la calidad del pensamiento antes de mejorar la cantidad de código generado.
