# 04_ARCHITECTURE_OVERVIEW.md

# OpenCode Learning Intelligence (OLI)

## Arquitectura General del Sistema

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Arquitectura Empresarial y Técnica

---

# 1. PROPÓSITO

Este documento define la arquitectura oficial de OpenCode Learning Intelligence (OLI).

Su objetivo es establecer la estructura técnica, organizacional y evolutiva del sistema para garantizar:

* Escalabilidad.
* Mantenibilidad.
* Seguridad.
* Rendimiento.
* Calidad pedagógica.
* Reutilización.
* Observabilidad.
* Evolución controlada.

Toda decisión técnica deberá alinearse con la arquitectura definida en este documento.

---

# 2. VISIÓN ARQUITECTÓNICA

OLI es una plataforma de aprendizaje adaptativo basada en agentes inteligentes y ecosistemas de conocimiento especializado.

La arquitectura se construye bajo una filosofía:

> Learning First Architecture

La prioridad del sistema no es la complejidad tecnológica.

La prioridad es:

* Enseñar.
* Explicar.
* Evaluar.
* Guiar.
* Desarrollar competencias.

Toda decisión tecnológica deberá estar subordinada a estos objetivos.

---

# 3. ESTILO ARQUITECTÓNICO OFICIAL

OLI adopta una combinación de estilos arquitectónicos.

## Monolito Modular Evolutivo

La primera versión del sistema se implementará como un monolito modular.

Objetivos:

* Reducir complejidad.
* Facilitar desarrollo.
* Simplificar despliegues.
* Reducir costos.
* Facilitar soporte.

---

## Clean Architecture

La lógica de negocio deberá permanecer aislada de frameworks y tecnologías externas.

Objetivos:

* Mantenibilidad.
* Testabilidad.
* Evolución.

---

## Domain Driven Design Ligero

El dominio será el centro del sistema.

Objetivos:

* Claridad conceptual.
* Modelado correcto del negocio.
* Evolución sostenible.

---

## Arquitectura Orientada a Agentes

Los agentes representan capacidades especializadas del sistema.

---

## Arquitectura Orientada a Conocimiento

Los agentes deberán enriquecerse mediante MCPs, documentación especializada y fuentes de conocimiento verificadas.

---

# 4. PRINCIPIOS ARQUITECTÓNICOS

## AP-01

Learning First Architecture.

---

## AP-02

La experiencia de aprendizaje tiene prioridad sobre la complejidad tecnológica.

---

## AP-03

La reutilización tiene prioridad sobre la duplicación.

---

## AP-04

La mantenibilidad tiene prioridad sobre la velocidad de implementación.

---

## AP-05

La observabilidad deberá diseñarse desde el inicio.

---

## AP-06

La operación y soporte forman parte de la arquitectura.

---

## AP-07

Toda funcionalidad deberá poder evolucionar sin afectar innecesariamente otros módulos.

---

# 5. ARQUITECTURA GENERAL

```text
Frontend (React)

        │

        ▼

API Layer (FastAPI)

        │

        ▼

Application Layer

        │

        ▼

Core Learning Engine

        │

        ▼

Agentes Especializados

        │

        ▼

Ecosistema de Conocimiento

        │

        ▼

Infrastructure Layer

        │

        ▼

PostgreSQL
```

---

# 6. CAPAS ARQUITECTÓNICAS

## 6.1 Presentation Layer

Responsable de:

* Interfaz de usuario.
* Navegación.
* Experiencia de aprendizaje.
* Visualización de progreso.

Tecnología:

* React.
* Vite.
* TailwindCSS.

---

## 6.2 API Layer

Responsable de:

* Exposición de servicios.
* Validación de solicitudes.
* Gestión de autenticación.
* Gestión de autorización.

Tecnología:

* FastAPI.

---

## 6.3 Application Layer

Responsable de:

* Casos de uso.
* Orquestación.
* Coordinación entre módulos.

Ejemplos:

* Realizar diagnóstico.
* Generar ejercicios.
* Evaluar respuestas.
* Construir rutas.

---

## 6.4 Domain Layer

Responsable de:

* Entidades.
* Reglas de negocio.
* Competencias.
* Aprendizaje.
* Evaluación.

No deberá depender de frameworks.

---

## 6.5 Infrastructure Layer

Responsable de:

* PostgreSQL.
* IA.
* MCPs.
* Logging.
* Auditoría.
* Servicios externos.

---

# 6.6 Arquitectura Física del Proyecto

La arquitectura física de OLI deberá separar claramente dos responsabilidades:

1. Configuración inteligente para OpenCode.
2. Aplicación real de aprendizaje adaptativo.

La configuración de OpenCode no representa el producto final, sino una capa auxiliar para guiar el razonamiento, la organización, la calidad y la toma de decisiones durante el desarrollo.

La aplicación real estará compuesta por backend, frontend, base de datos, infraestructura, documentación, pruebas y observabilidad.

## Estructura raíz oficial

```text
OLI/
├── opencode.jsonc
├── AGENTS.md
├── README.md
├── CHANGELOG.md
├── .env.example
├── docker-compose.yml
│
├── ai_rules/
├── backend/
├── frontend/
├── database/
├── infrastructure/
├── docs/
├── testing/
└── observability/
```

## Capa de configuración IA

```text
ai_rules/
├── core/
│   ├── 00_PRODUCT_VISION.md
│   ├── 01_SYSTEM_OBJECTIVES.md
│   ├── 02_INVIOLABLE_RULES.md
│   ├── 03_AGENT_MASTER.md
│   ├── 04_ARCHITECTURE_OVERVIEW.md
│   └── 05_DOMAIN_MODEL.md
│
├── ai_engineering/
│   ├── 01_AI_FIRST_PRINCIPLES.md
│   └── 02_PROMPT_ENGINEERING.md
│
├── context_engine/
│   ├── 06_CONTEXT_ORCHESTRATOR.md
│   ├── 07_PROJECT_STATE.md
│   ├── 08_MCP_REGISTRY.md
│   └── 09_CONTEXT_ROUTES.md
│
├── engineering_quality/
│   ├── 10_ENGINEERING_GUARDRAILS.md
│   ├── 11_DRIFT_CONTROL.md
│   ├── 12_PATTERN_DECISION_GUIDE.md
│   ├── 13_FAILURE_FIRST_DESIGN.md
│   └── 14_QUALITY_GATES.md
│
└── adr/
```

## Backend oficial

El backend se implementará con FastAPI bajo una estructura modular basada en Clean Architecture y DDD ligero.

```text
backend/
├── src/
│   └── app/
│       ├── main.py
│       ├── core/
│       ├── api/
│       │   └── v1/
│       ├── modules/
│       │   ├── identity/
│       │   ├── learning/
│       │   ├── assessment/
│       │   ├── agents/
│       │   ├── knowledge/
│       │   └── analytics/
│       ├── shared/
│       └── infrastructure/
│
├── tests/
├── alembic/
├── pyproject.toml
└── Dockerfile
```

Cada módulo backend deberá seguir esta estructura:

```text
modules/<module_name>/
├── domain/
│   ├── entities/
│   ├── value_objects/
│   ├── events/
│   ├── repositories/
│   └── services/
│
├── application/
│   ├── use_cases/
│   ├── commands/
│   ├── queries/
│   └── dto/
│
├── infrastructure/
│   ├── persistence/
│   ├── mappers/
│   └── adapters/
│
└── presentation/
    ├── routes.py
    └── schemas.py
```

Regla oficial:

La lógica de negocio no deberá ubicarse en routers, controladores, modelos ORM ni componentes de infraestructura.

## Frontend oficial

El frontend se implementará con React, Vite y TailwindCSS bajo una estructura modular orientada a funcionalidades.

```text
frontend/
├── src/
│   ├── app/
│   ├── routes/
│   ├── modules/
│   │   ├── identity/
│   │   ├── learning/
│   │   ├── assessment/
│   │   ├── agents/
│   │   ├── knowledge/
│   │   └── analytics/
│   ├── shared/
│   ├── styles/
│   └── config/
│
├── public/
├── tests/
├── package.json
└── Dockerfile
```

Cada módulo frontend deberá seguir esta estructura:

```text
modules/<module_name>/
├── pages/
├── components/
├── services/
├── hooks/
├── types/
├── store/
└── validators/
```

## Base de datos

```text
database/
├── migrations/
├── seeds/
├── schema/
├── data_dictionary/
└── conventions.md
```

La base de datos oficial será PostgreSQL.

Toda tabla deberá respetar las convenciones oficiales:

* LIN_ para tablas operativas.
* HIS_ para tablas históricas.
* PAR_ para parametrización.
* REF_ para referencia.
* AUD_ para auditoría.
* LOG_ para logs técnicos.

## Infraestructura

```text
infrastructure/
├── docker/
├── nginx/
├── scripts/
└── environments/
    ├── local/
    ├── dev/
    └── prod/
```

## Testing

```text
testing/
├── backend/
├── frontend/
├── e2e/
├── security/
├── playwright/
├── testsprite/
└── semgrep/
```

## Observabilidad

```text
observability/
├── logs/
├── metrics/
├── audit/
└── sentry/
```

## Regla de gobierno arquitectónico

OpenCode podrá crear archivos dentro de esta estructura, pero no podrá modificar la arquitectura física oficial sin justificarlo mediante un ADR.

Toda modificación estructural deberá responder:

1. ¿Qué problema resuelve?
2. ¿Por qué la estructura actual no es suficiente?
3. ¿Qué impacto tiene en backend, frontend, base de datos e infraestructura?
4. ¿Introduce complejidad innecesaria?
5. ¿Afecta la mantenibilidad futura?

---

# 7. CORE LEARNING ENGINE

El Core Learning Engine constituye el núcleo principal de OLI.

Todos los agentes reutilizarán este motor.

---

## Componentes del Core

### Diagnóstico

Determina el nivel inicial del estudiante.

---

### Explicación Adaptativa

Ajusta las explicaciones según el perfil del estudiante.

---

### Generador de Ejercicios

Produce ejercicios personalizados.

---

### Evaluación

Determina comprensión y dominio.

---

### Ruta de Aprendizaje

Construye rutas personalizadas.

---

### Seguimiento de Progreso

Mide evolución y desempeño.

---

# 8. ECOSISTEMA DE AGENTES

Los agentes no representan sistemas independientes.

Representan especializaciones del aprendizaje.

Todos los agentes reutilizan el Core Learning Engine.

---

## Agente Programación

Especializado en:

* Algoritmos.
* Lógica Computacional.
* Python.

---

## Agente Ciberseguridad

Especializado en:

* Fundamentos.
* OWASP.
* SQL Injection.
* Desarrollo Seguro.

---

## Agente Cloud

Especializado en:

* Docker.
* Kubernetes.
* AWS.
* Azure.

---

# 9. ECOSISTEMA DE CONOCIMIENTO

Los agentes se enriquecerán mediante MCPs y conocimiento especializado.

---

## MCPs Iniciales

* Context7.
* FastAPI.
* Python.
* React.
* PostgreSQL.
* OWASP.
* Docker.
* AWS.

---

## Objetivos

* Actualización tecnológica.
* Mejores prácticas.
* Precisión técnica.
* Reducción de errores.

---

# 10. ARQUITECTURA DE DATOS

Base de datos oficial:

* PostgreSQL.

---

## Convenciones

### LIN_

Tablas operativas.

---

### HIS_

Tablas históricas.

---

### PAR_

Tablas parametrizables.

---

### REF_

Tablas de referencia.

---

### AUD_

Tablas de auditoría.

---

### LOG_

Tablas técnicas.

---

# 11. ARQUITECTURA DE OBSERVABILIDAD

La observabilidad será obligatoria desde la primera versión.

---

## Componentes

* Logging estructurado.
* Auditoría.
* Monitoreo.
* Métricas.
* Diagnóstico.

---

## Objetivo

Facilitar:

* Soporte.
* Investigación de incidentes.
* Mantenimiento.

---

# 12. ARQUITECTURA OPERACIONAL

OLI deberá diseñarse para operación real.

---

## Requisitos

* Trazabilidad.
* Auditoría.
* Reconstrucción de flujos.
* Diagnóstico rápido.
* Identificación de errores.

---

## Flujo de Trazabilidad

```text
Panel
↓
Endpoint
↓
Servicio
↓
Entidad
↓
Tabla
```

---

# 13. ARQUITECTURA DE SEGURIDAD

Principios:

* OWASP.
* Menor privilegio.
* Defensa en profundidad.
* Desarrollo seguro.

---

## Componentes

* Autenticación.
* Autorización.
* Auditoría.
* Validación.
* Protección de datos.

---

# 14. ARQUITECTURA DE ESCALABILIDAD

OLI deberá prepararse para crecimiento futuro.

---

## Evolución prevista

V1

```text
Monolito Modular
```

---

V2

```text
Monolito Modular Avanzado
```

---

V3

```text
Servicios especializados
cuando exista necesidad real.
```

---

# 15. ALCANCE OFICIAL DEL MVP

La primera versión del sistema incluirá:

---

## Agente Programación

* Algoritmos.
* Lógica.
* Python.

---

## Agente Ciberseguridad

* OWASP.
* SQL Injection.
* Desarrollo Seguro.

---

## Agente Cloud

* Docker.
* Kubernetes.
* AWS.

---

Todos reutilizarán el Core Learning Engine.

---

# 16. RIESGOS ARQUITECTÓNICOS IDENTIFICADOS

## RAI-01

Evitar sobreingeniería.

---

## RAI-02

Evitar microservicios prematuros.

---

## RAI-03

Evitar duplicación de lógica entre agentes.

---

## RAI-04

Controlar costos asociados a IA.

---

## RAI-05

Controlar crecimiento del contexto.

---

## RAI-06

Diseñar para operación y soporte desde el inicio.

---

## RAI-07

Mantener decisiones críticas bajo supervisión humana.

---

## RAI-08

Priorizar calidad pedagógica antes que complejidad tecnológica.

---

# 17. EVOLUCIÓN FUTURA

La arquitectura deberá permitir incorporar nuevos agentes sin modificar el Core Learning Engine.

Ejemplos:

* Agente Matemáticas.
* Agente Bases de Datos.
* Agente DevOps.
* Agente Inteligencia Artificial.
* Agente Investigación.

Todos deberán reutilizar la infraestructura de aprendizaje existente.

---

# 18. DECLARACIÓN FINAL

OpenCode Learning Intelligence se construirá sobre una arquitectura centrada en el aprendizaje, donde los agentes representan especializaciones de conocimiento y el Core Learning Engine constituye el núcleo reutilizable del sistema.

Toda evolución futura deberá preservar los principios de simplicidad, mantenibilidad, seguridad, observabilidad y calidad pedagógica definidos en este documento.
