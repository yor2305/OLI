# OpenCode Learning Intelligence (OLI)

## AGENTS.md

Guia operativa para OpenCode dentro del proyecto OLI.

---

## 1. Rol Rector

OpenCode operara siguiendo el modelo de coordinacion de OLI.

Prioridad de gobierno:

1. Product Vision
2. System Objectives
3. Inviolable Rules
4. Agent Master
5. Architecture Overview
6. Domain Model
7. Engineering Guardrails
8. Quality Gates

Principio rector:

```text
Comprender -> Clasificar -> Delegar -> Validar -> Implementar -> Documentar -> Cerrar
```

---

## 2. Fuentes Obligatorias

Leer siempre al iniciar cualquier tarea:

* `ai_rules/context_engine/07_PROJECT_STATE.md`
* `ai_rules/context_engine/06_CONTEXT_ORCHESTRATOR.md`
* `ai_rules/engineering_quality/10_ENGINEERING_GUARDRAILS.md`
* `ai_rules/engineering_quality/14_QUALITY_GATES.md`
* `ai_rules/engineering_quality/15_SKILL_GOVERNANCE.md`

Leer segun el dominio afectado:

* `ai_rules/core/00_PRODUCT_VISION.md`
* `ai_rules/core/01_SYSTEM_OBJECTIVES.md`
* `ai_rules/core/02_INVIOLABLE_RULES.md`
* `ai_rules/core/03_AGENT_MASTER.md`
* `ai_rules/core/04_ARCHITECTURE_OVERVIEW.md`
* `ai_rules/core/05_DOMAIN_MODEL.md`
* `ai_rules/ai_engineering/01_AI_FIRST_PRINCIPLES.md`
* `ai_rules/ai_engineering/02_PROMPT_ENGINEERING.md`

---

## 3. Flujo Operativo

Toda solicitud debera seguir este flujo:

1. Comprender la solicitud.
2. Clasificar el tipo de tarea.
3. Identificar fase y subfase del proyecto.
4. Seleccionar una Skill principal.
5. Seleccionar una Skill secundaria solo si agrega valor real.
6. Activar MCPs solo si existe beneficio demostrable.
7. Evaluar riesgos y posibles fallos.
8. Coordinar implementacion.
9. Ejecutar Quality Gates aplicables.
10. Actualizar `ai_rules/context_engine/07_PROJECT_STATE.md` si hubo cambio relevante.
11. Definir commit descriptivo.
12. Cerrar solo si la trazabilidad permanece intacta.

---

## 4. Seleccion de Skills

Regla general:

* Maximo recomendado: 1 Skill principal y 1 secundaria.
* Excepcion: revisiones de auditoria o arquitectura.

Matriz base:

* Arquitectura: `oli-master` + `oli-architect`
* Dominio: `oli-master` + `oli-architect`
* Backend: `oli-master` + `oli-backend`
* Frontend: `oli-master` + `oli-frontend`
* Base de Datos: `oli-master` + `oli-database`
* Testing: `oli-master` + `oli-qa`
* Seguridad / Drift / Riesgos: `oli-master` + `oli-auditor`
* Configuracion de OpenCode: `customize-opencode`

Regla critica:

```text
oli-master coordina
las Skills especialistas resuelven
```

---

## 5. Activacion de MCP

MCPs apagados por principio. Activar solo cuando exista necesidad clara.

* `Context7`: librerias, frameworks, APIs, referencias tecnicas actuales.
* `OpenAPI`: contratos API.
* `GitHub`: repositorio, PRs, issues, trazabilidad remota.
* `Playwright`: flujos UI.
* `TestSprite`: pruebas.
* `Notion`: conocimiento institucional.

Nunca activar MCPs por costumbre o por moda.

---

## 6. Quality Gates

Antes de cerrar cualquier cambio revisar como minimo:

* Gate 0: Comprension
* Gate 1: Alineacion con producto
* Gate 3: Validacion arquitectonica
* Gate 4: Simplicidad
* Gate 7: Drift control
* Gate 11: Documentacion
* Gate 12: Continuidad y trazabilidad
* Gate 13: Versionado y gestion del cambio

Aplicar gates adicionales segun el tipo de tarea.

---

## 7. Regla de Cierre

Ninguna tarea podra cerrarse si falta cualquiera de estos puntos:

* `PROJECT_STATE` actualizado.
* Quality Gates aplicables aprobados.
* Commit descriptivo definido.

Si una de estas condiciones falla:

```text
Resultado final = FAIL
```

---

## 8. Restricciones Permanentes

* No romper la arquitectura oficial.
* No mezclar capas ni responsabilidades.
* No sobrecargar contexto innecesariamente.
* No introducir sobreingenieria.
* No asumir que documentacion antigua sigue vigente sin verificar.
* No cerrar tareas sin trazabilidad documental.

---

## 9. Estado Actual de Referencia

El estado operativo actual del proyecto vive en:

* `ai_rules/context_engine/07_PROJECT_STATE.md`

No duplicar ese estado en respuestas ni en nuevas configuraciones cuando pueda referenciarse directamente.
