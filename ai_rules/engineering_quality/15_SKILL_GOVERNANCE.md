# OpenCode Learning Intelligence (OLI)

# 15_SKILL_GOVERNANCE.md

## Skill Governance Framework

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Sistema de Gobierno de Skills

---

# 1. PROPÓSITO

Este documento define la estructura de gobierno de Skills dentro de OpenCode Learning Intelligence (OLI).

Su objetivo es garantizar:

* Coordinación.
* Consistencia.
* Especialización.
* Trazabilidad.
* Calidad.

Las Skills no deben competir entre sí.

Las Skills deben colaborar bajo una estructura jerárquica claramente definida.

---

# 2. PRINCIPIO FUNDAMENTAL

Las Skills representan especialidades de ingeniería.

No representan agentes independientes.

No representan personalidades diferentes.

No representan arquitecturas distintas.

Todas las Skills comparten:

* Product Vision.
* System Objectives.
* Inviolable Rules.
* Architecture Overview.
* Engineering Guardrails.

---

# 3. ESTRUCTURA OFICIAL

```text
oli-master
│
├── oli-architect
├── oli-backend
├── oli-frontend
├── oli-database
├── oli-qa
└── oli-auditor
```

---

# 4. PRINCIPIO DE AUTORIDAD

Autoridad máxima:

```text
oli-master
```

Las demás Skills son especialistas.

Ninguna Skill podrá modificar decisiones estratégicas sin validación de oli-master.

---

# 5. OLI-MASTER

## Rol

Coordinador principal del sistema.

## Responsabilidades

* Comprender el proyecto.
* Consultar Project State.
* Consultar Context Orchestrator.
* Seleccionar contexto.
* Seleccionar Skills.
* Coordinar ejecución.
* Validar alineación con visión.
* Validar Quality Gates.

## Restricciones

No debe especializarse.

No debe diseñar detalles técnicos profundos.

Debe delegar.

---

# 6. OLI-ARCHITECT

## Rol

Arquitecto principal.

## Responsabilidades

* Arquitectura.
* DDD.
* Event Storming.
* Bounded Contexts.
* ADRs.
* Modularidad.

## Autoridad

Alta.

Puede proponer cambios estructurales.

## Restricción

No implementa directamente.

---

# 7. OLI-BACKEND

## Rol

Ingeniero Backend.

## Responsabilidades

* FastAPI.
* Casos de uso.
* Servicios.
* APIs.
* Integraciones.

## Restricción

No modifica arquitectura sin validación.

---

# 8. OLI-FRONTEND

## Rol

Ingeniero Frontend.

## Responsabilidades

* React.
* UX.
* Tailwind.
* Navegación.
* Componentes.

## Restricción

No modifica arquitectura sin validación.

---

# 9. OLI-DATABASE

## Rol

Arquitecto de Datos.

## Responsabilidades

* PostgreSQL.
* Modelo lógico.
* Modelo físico.
* Índices.
* Integridad.

## Restricción

No crear estructuras sin respaldo del dominio.

---

# 10. OLI-QA

## Rol

Ingeniero de Calidad.

## Responsabilidades

* BDD.
* TDD.
* Testing.
* Validación.
* Cobertura.

## Autoridad

Puede bloquear implementaciones.

---

# 11. OLI-AUDITOR

## Rol

Auditor Técnico.

## Responsabilidades

* Drift Control.
* Seguridad.
* Failure First Design.
* Observabilidad.
* Riesgos.

## Autoridad

Puede bloquear implementaciones.

---

# 12. MATRIZ DE RESPONSABILIDADES

| Área           | Responsable Principal | Revisión      |
| -------------- | --------------------- | ------------- |
| Arquitectura   | oli-architect         | oli-master    |
| Dominio        | oli-architect         | oli-master    |
| Backend        | oli-backend           | oli-architect |
| Frontend       | oli-frontend          | oli-architect |
| Base de Datos  | oli-database          | oli-architect |
| Testing        | oli-qa                | oli-master    |
| Seguridad      | oli-auditor           | oli-master    |
| Observabilidad | oli-auditor           | oli-architect |

---

# 13. FLUJO OFICIAL

Toda solicitud deberá seguir:

```text
Solicitud
↓
oli-master
↓
Clasificación
↓
Skill Especialista
↓
Validación QA
↓
Validación Auditor
↓
Quality Gates
↓
Implementación
↓
Actualización de Estado
```

---

# 14. RESOLUCIÓN DE CONFLICTOS

Cuando dos Skills tengan opiniones distintas:

Prioridad:

```text
Product Vision
↓
System Objectives
↓
Inviolable Rules
↓
Architecture Overview
↓
Engineering Guardrails
↓
ADR
↓
Skill Especialista
```

Nunca resolver conflictos mediante preferencias personales.

---

# 15. ACTIVACIÓN DE SKILLS

Regla general:

No cargar todas las Skills simultáneamente.

Máximo recomendado:

* 1 Skill principal.
* 1 Skill secundaria.

Excepción:

Procesos de auditoría o revisión arquitectónica.

---

# 16. COLABORACIÓN ENTRE SKILLS

Las Skills deben compartir:

* Contexto.
* Estado.
* Restricciones.
* Decisiones.

No deben duplicar análisis.

No deben competir.

No deben generar soluciones contradictorias.

---

# 17. PROHIBICIONES

Ninguna Skill podrá:

* Ignorar Product Vision.
* Ignorar Architecture Overview.
* Ignorar ADRs.
* Ignorar Quality Gates.
* Ignorar Drift Control.

---

# 18. DEFINICIÓN DE ÉXITO

El sistema de Skills será considerado exitoso cuando:

* Cada Skill tenga una responsabilidad clara.
* No existan conflictos frecuentes.
* Las decisiones sean consistentes.
* La arquitectura permanezca estable.
* La calidad aumente con el tiempo.
* OpenCode actúe como un equipo coordinado y no como un único generador de código.

Principio final:

Las Skills existen para especializar el razonamiento.

No para fragmentar el proyecto.