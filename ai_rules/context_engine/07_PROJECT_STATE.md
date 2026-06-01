# OpenCode Learning Intelligence (OLI)

# 07_PROJECT_STATE.md

## Estado Oficial del Proyecto

**Versión:** 1.4

**Estado:** Activo

**Clasificación:** Fuente Oficial de Estado y Continuidad

**Última Actualización:** 2026-05-31

---

# 1. PROPÓSITO

Este documento representa la fuente oficial del estado actual del proyecto.

Su objetivo es permitir que OpenCode:

* Sepa exactamente dónde se encuentra el proyecto.
* Conozca qué se ha realizado.
* Conozca qué está en construcción.
* Conozca qué está pendiente.
* Conozca qué riesgos existen.
* Conozca cuál es el siguiente paso lógico.
* Mantenga continuidad entre sesiones.
* Evite repetir trabajo ya realizado.

Este documento tiene prioridad máxima dentro del sistema de navegación de OLI.

---

# 2. ESTADO GENERAL

## Proyecto

OpenCode Learning Intelligence (OLI)

---

## Estado Actual

FASE DE IMPLEMENTACIÓN INICIAL

---

## Nivel de Madurez

Pre-MVP

---

## Objetivo Actual

Construir la primera integración funcional del producto a partir del bootstrap técnico ya validado.

---

# 3. VISIÓN RESUMIDA

OLI es una plataforma de aprendizaje adaptativo basada en inteligencia artificial, agentes especializados y rutas de aprendizaje personalizadas.

Su objetivo es acompañar estudiantes universitarios en:

* Diagnóstico.
* Aprendizaje.
* Práctica.
* Evaluación.
* Seguimiento.

Principio central:

Diagnosticar antes de enseñar.

Enseñar antes de evaluar.

Evaluar antes de avanzar.

---

# 4. FASE ACTUAL

## Fase Principal

Implementación

---

## Subfase Actual

Integración inicial de persistencia y contrato técnico del dominio Identity.

---

## Estado de la Subfase

En progreso.

---

# 5. ARQUITECTURA OFICIAL

## Estilo Arquitectónico

Monolito Modular Evolutivo.

---

## Backend

FastAPI

Python

PostgreSQL

SQLAlchemy

Alembic

---

## Frontend

React

Vite

TailwindCSS

---

## Infraestructura

Docker

Docker Compose

Nginx

---

# 6. DOMINIOS IDENTIFICADOS

## Identity Domain

Gestión de usuarios, autenticación y perfiles.

---

## Learning Domain

Contenido educativo y rutas de aprendizaje.

---

## Assessment Domain

Evaluaciones, resultados y progreso.

---

## Agent Domain

Agentes inteligentes especializados.

---

## Knowledge Domain

Gestión de conocimiento y contexto.

---

## Analytics Domain

Métricas y seguimiento académico.

---

# 7. COMPONENTES COMPLETADOS

## Arquitectura Documental

Estado: COMPLETADO

Documentos operativos bajo `ai_rules/core/`:

* 00_PRODUCT_VISION.md
* 01_SYSTEM_OBJECTIVES.md
* 02_INVIOLABLE_RULES.md
* 03_AGENT_MASTER.md
* 04_ARCHITECTURE_OVERVIEW.md
* 05_DOMAIN_MODEL.md

---

## Ingeniería IA

Estado: COMPLETADO

Documentos operativos:

* 01_AI_FIRST_PRINCIPLES.md
* 02_PROMPT_ENGINEERING.md

---

## Context Engine Base

Estado: COMPLETADO

Documentos operativos:

* 06_CONTEXT_ORCHESTRATOR.md
* 07_PROJECT_STATE.md

Pendientes relacionados:

* 08_MCP_REGISTRY.md
* 09_CONTEXT_ROUTES.md

---

## Engineering Quality Layer

Estado: COMPLETADO

Documentos operativos:

* 10_ENGINEERING_GUARDRAILS.md
* 11_DRIFT_CONTROL.md
* 12_PATTERN_DECISION_GUIDE.md
* 13_FAILURE_FIRST_DESIGN.md
* 14_QUALITY_GATES.md
* 15_SKILL_GOVERNANCE.md

---

## Skill Governance Base

Estado: COMPLETADO

Skills disponibles:

* oli-master
* oli-architect
* oli-backend
* oli-frontend
* oli-database
* oli-qa
* oli-auditor

---

## Capa Operativa de OpenCode

Estado: COMPLETADO

Elementos operativos:

* `opencode.jsonc`
* `AGENTS.md`

---

## Trazabilidad de Repositorio

Estado: COMPLETADO

Elementos operativos:

* Repositorio Git inicializado.
* Commits descriptivos de base documental.
* `README.md`
* `CHANGELOG.md`
* `.env.example`

---

## Bootstrap Técnico Inicial

Estado: COMPLETADO

Elementos operativos:

* `backend/pyproject.toml`
* `backend/src/app/main.py`
* Router base y endpoint `/api/v1/health`
* `frontend/package.json`
* `frontend/vite.config.js`
* `frontend/src/main.jsx`
* Integración frontend con `/api/v1/health`
* `database/schema/001_identity_base.sql`
* `database/seeds/001_identity_roles.sql`
* `database/data_dictionary/identity_domain.md`
* Configuración inicial de SQLAlchemy y Alembic
* Pruebas backend mínimas y build frontend validada

---

## Infraestructura Local Base

Estado: COMPLETADO

Elementos operativos:

* `docker-compose.yml`
* `backend/Dockerfile`
* `frontend/Dockerfile`
* `infrastructure/environments/local/postgres.env`
* `infrastructure/environments/local/backend.env`
* `infrastructure/environments/local/frontend.env`
* ADR para Docker Compose local de desarrollo
* Ejecución real validada de `postgres`, `backend` y `frontend`
* Migraciones Alembic ejecutadas sobre PostgreSQL real

---

# 8. COMPONENTES EN CONSTRUCCIÓN

## Normalización de Rutas Documentales

Estado: COMPLETADO

Observación:

* La estructura documental operativa ya fue consolidada bajo `ai_rules/`.
* `opencode.jsonc` y `AGENTS.md` fueron alineados con las rutas activas.

---

## Gobernanza MCP

Estado: PENDIENTE

Pendientes:

* 08_MCP_REGISTRY.md

---

## Context Routes

Estado: PENDIENTE

Pendientes:

* 09_CONTEXT_ROUTES.md

---

## Producto Ejecutable

Estado: EN PROGRESO

Pendientes:

* Persistencia ejecutable del dominio Identity con sesión y repositorios productivos.
* Siguientes contratos funcionales de Identity más allá del catálogo de roles.
* Integración funcional completa entre frontend, backend y database con datos reales.

---

# 9. MCP CONFIGURADOS

Actualmente disponibles:

* Notion MCP
* Context7 MCP
* OpenAPI MCP
* GitHub MCP
* TestSprite MCP
* Playwright MCP

Estado:

Configurados y disponibles para integración selectiva.

---

# 10. DECISIONES ARQUITECTÓNICAS APROBADAS

DA-001

OLI utilizará Monolito Modular Evolutivo.

Estado:

Aprobado.

---

DA-002

Backend basado en FastAPI.

Estado:

Aprobado.

---

DA-003

Frontend basado en React + Vite.

Estado:

Aprobado.

---

DA-004

PostgreSQL como base de datos principal.

Estado:

Aprobado.

---

DA-005

OpenCode no podrá modificar arquitectura oficial sin ADR.

Estado:

Aprobado.

---

DA-006

Docker Compose local será el mecanismo inicial de orquestación de desarrollo para `postgres`, `backend` y `frontend`.

Estado:

Aprobado mediante `ADR-001`.

---

# 11. RIESGOS ACTUALES

R-001

Sobrediseño de arquitectura antes del MVP.

---

R-002

Exceso de documentación sin implementación real.

---

R-003

Carga excesiva de contexto si se cargan documentos redundantes sin criterio.

---

R-004

Agregar MCPs sin estrategia clara ni beneficio verificable.

---

R-005

Perder enfoque del producto real si la estructura base no evoluciona rápidamente hacia artefactos ejecutables.

---

R-006

La base técnica ya corre contra PostgreSQL real, pero aún no existe flujo funcional completo más allá del catálogo inicial de roles y el healthcheck.

---

R-007

La ejecución local depende de Docker Desktop activo y de la disponibilidad del daemon para sostener la reproducibilidad del entorno.

---

# 12. SIGUIENTE PASO OFICIAL

Prioridad Máxima

Consolidar la primera integración funcional del producto sobre la base técnica ya validada.

Orden recomendado:

1. Extender el dominio Identity con contratos funcionales iniciales de usuario y sesión.
2. Conectar frontend con datos reales del backend más allá del healthcheck.
3. Consolidar persistencia productiva de Identity con repositorios y flujos de sesión.

---

# 13. DESPUÉS DE LA NORMALIZACIÓN OPERATIVA

Construir:

* MCP Registry.
* Context Routes.
* Bootstrap técnico del producto.

---

# 14. DESPUÉS DEL BOOTSTRAP TÉCNICO

Iniciar construcción del producto.

Orden recomendado:

1. Backend Base.
2. Base de Datos.
3. Frontend Base.
4. Integración IA.
5. Observabilidad.
6. MVP.

---

# 15. REGLAS DE ACTUALIZACIÓN

Este documento deberá actualizarse cuando exista:

* Cambio de fase.
* Cambio de subfase.
* Nueva decisión arquitectónica.
* Nuevo ADR.
* Nuevo riesgo.
* Nuevo hito completado.
* Cambio de prioridad.

---

# 16. DEFINICIÓN DE ÉXITO

El documento será considerado exitoso cuando cualquier agente, conversación o desarrollador pueda abrir este archivo y responder inmediatamente:

1. ¿Qué es OLI?
2. ¿Dónde estamos?
3. ¿Qué ya existe?
4. ¿Qué falta?
5. ¿Cuál es el siguiente paso?
6. ¿Qué riesgos existen?
7. ¿Qué decisiones ya fueron tomadas?
8. ¿Qué no debe modificarse?

---

# ÚLTIMA ACTIVIDAD

Fecha: 2026-05-31

Área: Gobierno Operativo / Configuración OpenCode

Descripción: Ajustado `Dockerfile` del backend para incluir Alembic, levantado el stack local con Docker Compose, ejecutadas migraciones reales y validada la integración de backend, frontend y PostgreSQL.

Commit: `41916ce` - `[INFRA] Validado stack local con Docker Compose`

Estado: En progreso

Próximo paso: Extender el dominio Identity con contratos funcionales iniciales de usuario y sesión sobre la persistencia ya validada.
