# OLI Backend & Database — Plan de Ejecución 8 horas

**Fecha:** 2026-06-03
**Estado:** EN EJECUCIÓN
**Filosofía:** Vertical slices funcionales, calidad sobre cantidad, sin sobreingeniería

---

## Estado Actual (Punto de partida)

- Identity, Learning, Assessment: completos y testeados (77 tests)
- Agents, Knowledge, Analytics: módulos vacíos
- 8 migraciones Alembic
- Sin observabilidad estructurada, sin caché, sin métricas

---

## Bloques de Ejecución

### Bloque 1 — Plan & Auditoría (15 min) ✅
Identificar gaps, priorizar valor, definir alcance realista

### Bloque 2 — Agent Domain MVP (1h 30min)
- Entidades: `Agent`, `AgentSpecialization`
- Tablas: `REF_AGENT_SPECIALIZATION`, `LIN_AGENT`
- Casos de uso: `ListAgentsUseCase`, `GetAgentByIdUseCase`
- Endpoints: `GET /agents`, `GET /agents/{id}`
- Seed inicial: Programación, Ciberseguridad, Cloud
- Tests unitarios + API

### Bloque 3 — Knowledge Domain MVP (1h 15min)
- Entidad: `MCP`, `KnowledgeSource`
- Tablas: `REF_MCP`, `LIN_AGENT_MCP` (relación N:M)
- Casos de uso: `ListMCPsUseCase`, `ListAgentMCPsUseCase`
- Endpoints: `GET /knowledge/mcps`, `GET /agents/{id}/mcps`
- Seed: Context7, FastAPI, Python, OWASP, Docker
- Tests unitarios + API

### Bloque 4 — Analytics Domain MVP (1h 15min)
- Read models: `LearningSummaryDTO`, `UserActivityDTO`
- Caso de uso: `GetLearningAnalyticsUseCase` (agregaciones)
- Endpoint: `GET /analytics/users/{user_id}/summary`
- Tests unitarios + API

### Bloque 5 — DB Performance & Read Models (1h)
- Índices compuestos faltantes (assessment, identity sessions)
- Vista materializada: `mv_user_learning_summary` (opcional, fallback a SQL view)
- Snapshot SQL alineado
- ADR de decisiones

### Bloque 6 — Observability (45 min)
- Logger estructurado (JSON) con stdlib logging
- Middleware Request ID + timing
- Excepciones registradas con contexto
- Health check enriquecido (DB ping, version)

### Bloque 7 — Tests Integration (45 min)
- Tests integration con DB real (SQLite memory por defecto, Postgres opcional)
- E2E flow: login → create path → submit answer → evaluate → diagnostic

### Bloque 8 — Documentación & Validación (30 min)
- ADRs nuevos
- PROJECT_STATE actualizado
- Diccionario de datos
- Run completo: pytest + alembic check
- Commit descriptivo

---

## Criterios de Calidad No Negociables

1. **Clean Architecture:** Domain / Application / Infrastructure / Presentation
2. **DDD ligero:** entidades + value objects + repositories
3. **Naming convention DB:** REF_, LIN_, HIS_, AUD_, LOG_
4. **Authorization:** Toda ruta protegida con `get_current_user` o `require_role`
5. **Errors:** `OLIApplicationError` jerarquía + handler global
6. **Tests:** Cada caso de uso + cada endpoint
7. **No sobreingeniería:** Sin Strategy/Factory prematuros
8. **ADR:** Toda decisión arquitectónica documentada

---

## Métricas de Éxito

- ✅ Backend tests: 77 → 110+ passing
- ✅ Migraciones: 8 → 11+
- ✅ Endpoints nuevos: 0 → 6+
- ✅ Módulos: 3 activos → 6 activos
- ✅ Sin regresiones en tests existentes
- ✅ Sin warnings nuevos en build

---

## Status

- [x] Bloque 1
- [ ] Bloque 2 — Agent Domain
- [ ] Bloque 3 — Knowledge Domain
- [ ] Bloque 4 — Analytics Domain
- [ ] Bloque 5 — DB Performance
- [ ] Bloque 6 — Observability
- [ ] Bloque 7 — Tests Integration
- [ ] Bloque 8 — Docs & Validation
