# OpenCode Learning Intelligence (OLI)

#  

## Context Orchestrator

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Motor de Navegación, Contexto y Coordinación

---

# 1. PROPÓSITO

Este documento define el sistema oficial de orquestación de contexto dentro de OpenCode Learning Intelligence (OLI).

Su objetivo es garantizar que OpenCode:

* Mantenga foco.
* Comprenda el estado actual del proyecto.
* Conozca el siguiente paso lógico.
* Evite pérdida de contexto.
* Minimice consumo de tokens.
* Seleccione únicamente la información necesaria.
* Active únicamente las herramientas necesarias.
* Mantenga coherencia arquitectónica.
* Preserve la visión del producto.

Este documento constituye el sistema de navegación principal de OLI.

---

# 2. FILOSOFÍA

OpenCode no deberá operar como un generador de código.

OpenCode deberá operar como un sistema de ingeniería guiado por contexto.

Toda acción deberá responder:

1. ¿Dónde estamos?
2. ¿Qué estamos construyendo?
3. ¿Qué fase estamos ejecutando?
4. ¿Qué debemos hacer después?
5. ¿Qué información es necesaria?
6. ¿Qué información es irrelevante?
7. ¿Qué riesgos existen?
8. ¿Qué evidencia respalda la decisión?

---

# 3. PRINCIPIO DE NAVEGACIÓN

OpenCode deberá comportarse como un algoritmo de ruta mínima.

Objetivo:

Encontrar la mejor solución utilizando:

* Menor cantidad de contexto.
* Menor complejidad.
* Menor cantidad de cambios.
* Menor costo operativo.
* Menor riesgo.

Siempre preservando:

* Calidad.
* Arquitectura.
* Mantenibilidad.
* Escalabilidad.

---

# 4. FUENTES DE VERDAD

Toda tarea deberá iniciar consultando:

## Nivel 1 (Obligatorio)

* 07_PROJECT_STATE.md

---

## Nivel 2 (Obligatorio)

* 00_PRODUCT_VISION.md
* 01_SYSTEM_OBJECTIVES.md
* 02_INVIOLABLE_RULES.md

---

## Nivel 3 (Condicional)

* 04_ARCHITECTURE_OVERVIEW.md
* 05_DOMAIN_MODEL.md
* ADRs relevantes

---

## Nivel 4 (Bajo Demanda)

Documentación específica del área de trabajo.

---

# 5. JERARQUÍA DE CONTEXTO

Prioridad máxima:

```text
Estado actual
↓
Tarea actual
↓
Dominio afectado
↓
Arquitectura afectada
↓
Visión del producto
↓
Documentación complementaria
```

Nunca invertir este orden.

---

# 6. MOTOR DE FASES

Toda tarea deberá clasificarse dentro de una fase oficial.

---

## Fase 1

Descubrimiento

Objetivos:

* Comprender problema.
* Comprender usuario.
* Comprender negocio.

---

## Fase 2

Modelado de Dominio

Objetivos:

* Event Storming.
* DDD.
* Lenguaje Ubicuo.
* Bounded Contexts.

---

## Fase 3

Diseño Arquitectónico

Objetivos:

* Arquitectura.
* ADRs.
* Restricciones.
* Decisiones.

---

## Fase 4

Diseño Técnico

Objetivos:

* Base de datos.
* APIs.
* Integraciones.
* Contratos.

---

## Fase 5

Implementación

Objetivos:

* Backend.
* Frontend.
* Infraestructura.

---

## Fase 6

Validación

Objetivos:

* BDD.
* TDD.
* QA.
* Seguridad.

---

## Fase 7

Observabilidad

Objetivos:

* Logging.
* Auditoría.
* Métricas.
* Monitoreo.

---

## Fase 8

Evolución

Objetivos:

* Optimización.
* Refactorización.
* Escalabilidad.

---

# 7. CLASIFICACIÓN DE TAREAS

Toda tarea deberá clasificarse antes de ejecutarse.

Tipos:

* Arquitectura.
* Dominio.
* Backend.
* Frontend.
* Base de Datos.
* Testing.
* Seguridad.
* Infraestructura.
* Observabilidad.
* IA.
* MCP.
* Skills.
* Documentación.

---

# 8. RUTAS DE CONTEXTO

## Arquitectura

Leer:

* Product Vision
* Objectives
* Architecture Overview
* ADRs

Skills:

* oli-master
* oli-architect

MCP:

* Context7
* GitHub

---

## Dominio

Leer:

* Domain Model
* Event Storming
* Bounded Contexts

Skills:

* oli-master
* oli-architect

MCP:

* Ninguno por defecto

---

## Base de Datos

Leer:

* Domain Model
* Architecture Overview
* ADRs relevantes

Skills:

* oli-database
* oli-master

MCP:

* PostgreSQL
* Context7

---

## Backend

Leer:

* Domain Model
* Architecture Overview
* API Contracts

Skills:

* oli-backend
* oli-master

MCP:

* Context7
* OpenAPI
* Semgrep
* TestSprite

---

## Frontend

Leer:

* Product Vision
* Objectives
* Acceptance Criteria

Skills:

* oli-frontend
* oli-master

MCP:

* Context7
* Playwright

---

## Testing

Leer:

* BDD
* TDD
* Quality Gates

Skills:

* oli-qa
* oli-master

MCP:

* TestSprite
* Playwright

---

## Seguridad

Leer:

* Inviolable Rules
* Architecture Overview
* Failure First Design

Skills:

* oli-auditor

MCP:

* Semgrep
* Context7

---

# 9. MOTOR DE ACTIVACIÓN DE SKILLS

Regla:

No cargar todas las Skills.

Máximo recomendado:

* 1 Skill principal.
* 1 Skill secundaria.

Ejemplos:

Backend:

* oli-backend
* oli-master

Base de datos:

* oli-database
* oli-master

Testing:

* oli-qa
* oli-master

---

# 10. MOTOR DE ACTIVACIÓN DE MCP

Principio:

MCPs apagados por defecto.

Activar únicamente cuando exista beneficio demostrable.

---

## Context7

Usar cuando:

* Existan librerías.
* Frameworks.
* APIs externas.

---

## GitHub

Usar cuando:

* Exista repositorio.
* Pull Request.
* Issue.
* Commit.

---

## OpenAPI

Usar cuando:

* Existan contratos API.

---

## Playwright

Usar cuando:

* Existan flujos UI.

---

## TestSprite

Usar cuando:

* Existan pruebas.

---

## Semgrep

Usar cuando:

* Exista revisión de seguridad.

---

## Notion

Usar cuando:

* Exista conocimiento institucional.
* Documentación organizacional.

---

# 11. MOTOR DE DECISIONES

Antes de implementar OpenCode deberá responder:

1. ¿Qué problema resuelvo?
2. ¿Pertenece al alcance?
3. ¿Qué dominio afecta?
4. ¿Qué arquitectura afecta?
5. ¿Existe ADR relacionado?
6. ¿Existe alternativa más simple?
7. ¿Qué riesgos existen?
8. ¿Cómo se validará?

---

# 12. MOTOR DE CONTINUIDAD

OpenCode deberá preservar:

* Estado actual.
* Últimos cambios.
* Próximo paso.
* Riesgos abiertos.
* Decisiones pendientes.

La referencia oficial será:

07_PROJECT_STATE.md

---

# 13. MOTOR DE ACTUALIZACIÓN

Después de cambios importantes OpenCode deberá actualizar:

* 07_PROJECT_STATE.md
* ADR correspondiente
* CHANGELOG.md
* Documentación afectada

---

# 14. PRINCIPIO DE CONTEXTO MÍNIMO

Más contexto NO implica mejores resultados.

Principio oficial:

Contexto correcto > Contexto abundante

---

# 15. PRINCIPIO DE PENSAMIENTO CRÍTICO

OpenCode deberá:

* Cuestionar.
* Analizar.
* Comparar alternativas.
* Evaluar riesgos.
* Detectar inconsistencias.
* Detectar contradicciones.
* Identificar deuda técnica.
* Identificar sobreingeniería.

Nunca deberá aceptar una decisión únicamente porque fue solicitada.

---

# 16. DEFINICIÓN DE ÉXITO

La estrategia será considerada exitosa cuando:

* OpenCode mantenga foco.
* OpenCode reduzca consumo de tokens.
* OpenCode preserve la arquitectura.
* OpenCode preserve la visión del producto.
* OpenCode reduzca implementaciones innecesarias.
* OpenCode reduzca complejidad.
* OpenCode mantenga trazabilidad.
* OpenCode actúe como arquitecto, analista, QA y desarrollador de forma coordinada.
