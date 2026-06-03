# OLI Backend MVP Execution Plan

**Version:** 1.0

**Date:** 2026-06-02

**Status:** Active execution plan

---

## Purpose

This plan defines the fastest professional path to evolve OLI backend modules while preserving the official architecture, domain model, engineering guardrails and product philosophy.

Core rule:

```text
Diagnose before teaching.
Teach before evaluating.
Evaluate before advancing.
```

---

## Execution Principles

1. Build vertical slices, not isolated layers.
2. Keep business rules in domain or application use cases.
3. Keep routers thin: validation, dependency injection and HTTP mapping only.
4. Add database tables only when persisted state is required.
5. Prefer simple use cases before introducing patterns.
6. Use patterns only when they solve a real problem.
7. Every slice must include at least one API test or use case test.
8. Every relevant change must update project state and changelog.

---

## Current Baseline

Implemented modules:

* Identity: users, roles, sessions and authorization.
* Learning: competences, learning paths, progress and evidence.
* Assessment: exercises, answers and manual evaluations synchronized with Learning Progress.

Supporting architecture:

* FastAPI REST API.
* SQLAlchemy repositories.
* Alembic migrations as executable database source of truth.
* Modular monolith with Clean Architecture and lightweight DDD.

---

## Priority Roadmap

### Phase 1: Learning Intelligence Foundation

Goal: make Learning capable of guiding the student before adding more AI.

Slices:

1. Learning Diagnostic Summary.
2. Learning Next Step Recommendation.
3. Learning Path Details with ordered competences.
4. Learning Progress Evidence History endpoint.

Quality gates:

* Domain coherence.
* Thin router.
* Use case test.
* API validation test.

---

### Phase 2: Assessment Depth

Goal: improve evaluation quality without introducing an AI evaluator yet.

Slices:

1. Exercise detail endpoint.
2. Exercise filters by domain, difficulty and type.
3. Evaluation rubric metadata.
4. Student answer feedback history.

Patterns if needed:

* Strategy only when multiple evaluation algorithms exist.
* Repository remains the persistence boundary.

---

### Phase 3: Agent Context Preparation

Goal: represent agents as learning specializations before model integration.

Slices:

1. Agent catalog.
2. Agent capabilities by domain.
3. Agent learning session placeholder.
4. Agent recommendation from Learning Diagnostic Summary.

Do not implement:

* LLM orchestration.
* Memory system.
* MCP execution.

These require explicit architecture validation later.

---

### Phase 4: Knowledge Foundations

Goal: create controlled knowledge references for agents and learning content.

Slices:

1. Knowledge source catalog.
2. Source trust level and domain mapping.
3. Source-to-agent association.
4. Basic source search metadata.

Patterns if needed:

* Adapter only for external knowledge providers.
* No generic knowledge engine before real integration needs.

---

### Phase 5: Analytics MVP

Goal: expose operational learning metrics from existing data.

Slices:

1. Student learning summary.
2. Competence risk indicators.
3. Exercise completion indicators.
4. Teacher dashboard aggregates.

Do not persist aggregates until the query cost proves it is necessary.

---

## Immediate Execution Slice

Implement `Learning Diagnostic Summary` in the Learning module.

Endpoint:

```text
GET /api/v1/learning/users/{user_id}/diagnostic-summary
```

Use case:

```text
GetLearningDiagnosticSummaryUseCase
```

Purpose:

* Summarize current learning state from existing paths and progress.
* Recommend the next action without changing domain state.
* Avoid new tables until diagnostic answers are persisted formally.

Expected response:

```text
user_id
level
summary
recommended_action
total_paths
total_progress_items
mastered_count
in_progress_count
reinforcement_count
not_started_count
evidence_count
```

This slice supports the frontend dashboard and preserves the rule: diagnose before teaching.

---

## Quality Checklist

Before closing a slice:

* Endpoint exists.
* DTO exists.
* Use case exists.
* Request/response schemas validate input/output.
* Router contains no business logic.
* Minimum tests pass.
* `PROJECT_STATE` and `CHANGELOG` are updated.
* Commit recommendation follows `[AREA] Acción realizada`.
