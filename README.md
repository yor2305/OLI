# OpenCode Learning Intelligence (OLI)

Plataforma de aprendizaje adaptativo basada en agentes de inteligencia artificial, conocimiento especializado y rutas personalizadas para estudiantes universitarios de Ingenieria y Tecnologia.

## Estado actual

OLI se encuentra en fase de implementacion inicial y pre-MVP.

El foco actual del proyecto es consolidar:

* Gobierno operativo de OpenCode
* Contexto y trazabilidad documental
* Base arquitectonica oficial
* Bootstrap tecnico inicial validado de backend, frontend y database

## Estructura actual

```text
OLI/
├── AGENTS.md
├── README.md
├── opencode.jsonc
├── ai_rules/
│   ├── core/
│   ├── ai_engineering/
│   ├── context_engine/
│   ├── engineering_quality/
│   ├── adr/
│   └── ddd_bdd_tdd/
└── docs/
```

## Documentos clave

* `AGENTS.md`
* `ai_rules/context_engine/06_CONTEXT_ORCHESTRATOR.md`
* `ai_rules/context_engine/07_PROJECT_STATE.md`
* `ai_rules/core/04_ARCHITECTURE_OVERVIEW.md`
* `ai_rules/engineering_quality/14_QUALITY_GATES.md`
* `ai_rules/adr/ADR-001-docker-local-development.md`

## Proximo paso oficial

1. Levantar el entorno local con Docker Compose y PostgreSQL real.
2. Extender contratos funcionales de Identity sobre la base inicial.
3. Preparar la primera integración funcional completa entre frontend, backend y database.
