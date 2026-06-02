# OLI Official Architecture Blueprint

**Version:** 1.0

**Status:** Official proposal

**Date:** 2026-06-01

**Classification:** Architecture Blueprint

---

## 1. Purpose

This document defines the official architecture blueprint for OpenCode Learning Intelligence (OLI), starting from the current implemented baseline:

* Identity backend and frontend integration.
* Learning competence catalog.
* Learning paths.
* Learning progress with minimum evidence.
* Alembic as executable database source of truth.
* SQL snapshots and data dictionaries as documentary support.
* ADR-001, ADR-002 and ADR-003.

The goal is to provide a clear, modular and scalable direction without introducing premature complexity.

---

## 2. Architecture Principles

OLI must grow as an adaptive learning platform, not as a chatbot, not as a traditional LMS and not as a technology showcase.

Core product principle:

```text
Diagnose before teaching
Teach before evaluating
Evaluate before advancing
```

Core architecture principle:

```text
Domain first
Application use cases second
Presentation and infrastructure last
```

Core evolution principle:

```text
Modular Monolith
Clear bounded contexts
Incremental vertical slices
Internal events only when needed
External services only when justified
```

---

## 3. Mandatory Architecture Style

OLI keeps the official style already approved in the architecture documentation:

```text
Modular Evolutionary Monolith
+ Clean Architecture
+ Lightweight DDD
+ Agent-oriented learning capabilities
+ Knowledge-oriented AI integration
```

The system must not move to microservices during the current Pre-MVP stage.

---

## 4. Current Baseline

Current implemented foundation:

```text
Frontend React/Vite
    |
    v
FastAPI REST API
    |
    v
Application Use Cases
    |
    v
Domain Entities and Rules
    |
    v
SQLAlchemy Repositories
    |
    v
PostgreSQL
```

Current bounded contexts with implementation evidence:

* Identity: users, roles, sessions, authentication and user status management.
* Learning: competences, learning paths, learning progress and progress evidence.

Current architectural decisions:

* ADR-001: Docker Compose local development.
* ADR-002: Alembic as database schema source of truth.
* ADR-003: Learning progress evidence and transition control.

---

## 5. Target Modular Map

OLI is organized around six primary bounded contexts:

```text
OLI
|-- Identity Context
|-- Learning Context
|-- Assessment Context
|-- Agent Context
|-- Knowledge Context
|-- Analytics Context
|-- Shared Kernel (limited)
`-- Infrastructure
```

Shared Kernel must remain small and must not become a dumping ground.

Allowed shared elements:

* Database session infrastructure.
* Base configuration.
* Common technical errors.
* Cross-cutting security utilities.
* Generic pagination or API helpers when proven reusable.

Not allowed in Shared Kernel:

* Learning rules.
* Assessment scoring.
* Agent prompts.
* Knowledge retrieval logic.
* UI business flows.

---

## 6. Bounded Contexts

### 6.1 Identity Context

Purpose:

Manage users, roles, permissions, sessions, authentication and authorization.

Responsibilities:

* User registration.
* Login and logout.
* Active sessions.
* Role catalog.
* User status changes.
* Future authorization policies.

Must not own:

* Learning progress.
* Assessment results.
* Agent conversations.
* Knowledge sources.

Main tables:

```text
LIN_IDENTITY_USER
REF_IDENTITY_ROLE
LIN_IDENTITY_SESSION
AUD_IDENTITY_USER_LOG
```

---

### 6.2 Learning Context

Purpose:

Manage the adaptive learning process around competences, paths, progress and evidence.

Responsibilities:

* Competence catalog.
* Learning path creation.
* Ordered competence path composition.
* Learning progress status.
* Minimum progress evidence.
* Future adaptive route recommendations.

Must not own:

* Formal answer evaluation.
* Scoring rubrics.
* Agent prompt orchestration.
* Institutional analytics aggregation.

Main tables:

```text
REF_LEARNING_COMPETENCE
LIN_LEARNING_PATH
LIN_LEARNING_PATH_COMPETENCE
LIN_LEARNING_PROGRESS
HIS_LEARNING_PROGRESS_EVIDENCE
```

Core rule:

```text
Progress changes only when minimum evidence exists.
```

---

### 6.3 Assessment Context

Purpose:

Evaluate learning evidence through exercises, student answers, results and feedback.

Responsibilities:

* Exercise generation metadata.
* Student answers.
* Evaluation results.
* Feedback.
* Mastery evidence for Learning.

Must not own:

* Learning path structure.
* User sessions.
* Agent memory.

Expected relationship with Learning:

```text
AssessmentResult
    |
    v
LearningProgressEvidence
    |
    v
LearningProgress transition
```

Assessment produces evidence. Learning decides progress.

---

### 6.4 Agent Context

Purpose:

Manage specialized AI learning agents and conversations.

Responsibilities:

* Agent definition.
* Agent specialization.
* Agent configuration.
* Conversations.
* Messages.
* Interaction trace.

Must not own:

* Knowledge documents.
* Formal assessment scoring.
* Persistent learning progress rules.

Expected agents:

```text
Programming Agent
Cybersecurity Agent
Cloud Agent
```

Agent rule:

```text
Agents assist learning use cases; they do not replace the Learning Engine.
```

---

### 6.5 Knowledge Context

Purpose:

Manage knowledge sources, documents, MCPs and contextual retrieval for agents.

Responsibilities:

* Knowledge sources.
* MCP registry.
* Documents.
* Context packages.
* Source confidence.
* Source versioning.

Must not own:

* Student progress.
* User authorization.
* Evaluation results.

Expected tables:

```text
REF_KNOWLEDGE_SOURCE
LIN_KNOWLEDGE_DOCUMENT
PAR_MCP_CONFIGURATION
HIS_KNOWLEDGE_CONTEXT_USE
```

---

### 6.6 Analytics Context

Purpose:

Transform learning and interaction data into indicators, risks and recommendations.

Responsibilities:

* Learning metrics.
* Progress indicators.
* Risk signals.
* Recommendation records.
* Teacher and institutional dashboards.

Must not own:

* Source-of-truth progress transitions.
* Assessment scoring rules.
* Agent conversation logic.

Analytics rule:

```text
Analytics reads and derives; it must not become the owner of operational domain rules.
```

---

## 7. Backend Blueprint

Every backend module follows this structure:

```text
modules/<context>/
|-- domain/
|   |-- entities.py
|   |-- value_objects/
|   |-- services/
|   |-- repositories.py
|   `-- errors.py
|
|-- application/
|   |-- commands/
|   |-- queries/
|   |-- dto/
|   `-- errors.py
|
|-- infrastructure/
|   |-- persistence/
|   |-- adapters/
|   `-- mappers/
|
`-- presentation/
    |-- routes.py
    `-- schemas.py
```

Rules:

* Domain must not import FastAPI, SQLAlchemy or Pydantic.
* Application coordinates use cases and maps domain errors to application errors.
* Presentation validates HTTP input and maps application errors to HTTP status codes.
* Infrastructure implements repositories and external adapters.
* Routers must not contain business rules.
* ORM models must not become domain entities.

---

## 8. Frontend Blueprint

Frontend follows feature modules aligned with bounded contexts:

```text
frontend/src/
|-- app/
|   |-- router/
|   |-- providers/
|   `-- layout/
|
|-- modules/
|   |-- identity/
|   |-- learning/
|   |-- assessment/
|   |-- agents/
|   |-- knowledge/
|   `-- analytics/
|
|-- shared/
|   |-- components/
|   |-- api/
|   |-- feedback/
|   `-- validation/
|
`-- styles/
```

Every frontend module follows:

```text
modules/<context>/
|-- pages/
|-- components/
|-- services/
|-- hooks/
|-- types/
`-- validators/
```

Rules:

* UI does not own business rules.
* Components do not know database structures.
* Services consume API contracts.
* Screens must have traceable panel IDs.
* Every user action that changes state must provide visual feedback.

Example traceability:

```text
PNL_LEARNING_PROGRESS
    |
    v
PATCH /api/v1/learning/progress/{progress_id}
    |
    v
UpdateLearningProgressUseCase
    |
    v
LearningProgress.transition_to()
    |
    v
LIN_LEARNING_PROGRESS
    |
    v
HIS_LEARNING_PROGRESS_EVIDENCE
```

---

## 9. Database Blueprint

Official table prefixes:

```text
LIN_ = operational tables
HIS_ = historical tables
PAR_ = parameterization tables
REF_ = reference tables
AUD_ = audit tables
LOG_ = technical log tables
```

Do not introduce alternative prefixes such as `DB_PAR` because the official convention already defines table responsibility.

Database evolution rule:

```text
Alembic migration
    |
    v
SQL snapshot
    |
    v
Data dictionary
    |
    v
Project State update when relevant
```

Current conceptual relationship:

```text
LIN_IDENTITY_USER
    |
    | 1:N
    v
LIN_LEARNING_PATH
    |
    | 1:N
    v
LIN_LEARNING_PROGRESS
    |
    | 1:N
    v
HIS_LEARNING_PROGRESS_EVIDENCE
```

Future Assessment relationship:

```text
LIN_ASSESSMENT_EXERCISE
    |
    v
LIN_ASSESSMENT_STUDENT_RESPONSE
    |
    v
LIN_ASSESSMENT_RESULT
    |
    v
HIS_LEARNING_PROGRESS_EVIDENCE
```

---

## 10. API Blueprint

REST API namespaces:

```text
/api/v1/identity
/api/v1/learning
/api/v1/assessment
/api/v1/agents
/api/v1/knowledge
/api/v1/analytics
```

API rules:

* Every input is validated with Pydantic schemas.
* Every endpoint delegates to one use case or query.
* Application errors are translated to HTTP errors in presentation.
* API versioning starts at `/api/v1`.
* Sensitive endpoints must receive authorization before production usage.

---

## 11. AI and Agent Blueprint

AI is a capability, not the domain owner.

```text
User learning need
    |
    v
Agent Context
    |
    v
Learning / Assessment Use Cases
    |
    v
Knowledge Context
    |
    v
MCPs / documents / trusted sources
```

Rules:

* No agent depends exclusively on a language model.
* Every agent has a purpose, limits, inputs, outputs, tools and knowledge sources.
* Prompt strategy must be versioned when it becomes operationally relevant.
* Knowledge context must be minimal, specific and justified.
* MCPs are activated only when they add measurable value.

---

## 12. Event Storming Blueprint

Key commands:

```text
CreateUser
AuthenticateUser
CreateLearningPath
UpdateLearningProgress
CreateExercise
SubmitStudentAnswer
EvaluateAnswer
GenerateFeedback
StartAgentConversation
AttachKnowledgeSource
GenerateRecommendation
```

Key domain events:

```text
UserRegistered
UserAuthenticated
LearningPathCreated
LearningProgressUpdated
ProgressEvidenceRegistered
ExerciseGenerated
StudentAnswerSubmitted
AssessmentCompleted
FeedbackGenerated
AgentConversationStarted
KnowledgeSourceLinked
LearningRiskDetected
RecommendationGenerated
```

Initial aggregates:

```text
User
LearningPath
LearningProgress
Exercise
AssessmentResult
AgentConversation
KnowledgeSource
LearningMetric
```

Events are conceptual at this stage. Do not introduce an event bus until there is a real need.

---

## 13. Observability Blueprint

OLI must be diagnosable from the beginning.

Observation layers:

```text
AUD_ = critical business actions
LOG_ = technical diagnostics
HIS_ = historical functional facts
Metrics = aggregate operational and learning signals
```

Events to observe:

* Authentication attempts.
* Session termination.
* User status changes.
* Learning path creation.
* Learning progress updates.
* Assessment completion.
* Agent execution failures.
* MCP failures.
* Slow API responses.

---

## 14. Integration Rules

Allowed integration pattern:

```text
Use Case
    |
    v
Port / contract
    |
    v
Adapter
    |
    v
Target module or external service
```

Forbidden integration patterns:

```text
Router A calls Router B
Frontend decides academic progress rules
Repository from one context mutates another context without a contract
Agent directly writes LearningProgress
Assessment directly bypasses Learning transition rules
```

---

## 15. Roadmap

### Phase A - Current consolidation

* Integrate Learning progress in frontend with visual feedback.
* Add authorization strategy for sensitive endpoints.
* Keep database snapshots synchronized with Alembic.

### Phase B - Assessment initial slice

* Exercise entity.
* Student answer entity.
* Evaluation result entity.
* Feedback entity.
* Evidence handoff to Learning.

### Phase C - Agent initial slice

* Agent catalog.
* Conversation.
* Message.
* Agent interaction trace.
* Controlled use of Knowledge Context.

### Phase D - Knowledge initial slice

* Knowledge source registry.
* MCP registry.
* Knowledge documents.
* Context route selection.

### Phase E - Analytics initial slice

* Learning metrics.
* Progress indicators.
* Learning risk signals.
* Basic recommendations.

### Phase F - Observability hardening

* Audit consolidation.
* Technical logs.
* Metrics.
* Monitoring hooks.

---

## 16. Quality Gates

Every relevant change must pass:

```text
Gate 0  - Understanding
Gate 1  - Product alignment
Gate 2  - Domain validation
Gate 3  - Architecture validation
Gate 4  - Simplicity
Gate 6  - Implementation quality
Gate 7  - Drift control
Gate 8  - Failure first
Gate 9  - Testing
Gate 11 - Documentation
Gate 12 - Continuity and traceability
Gate 13 - Versioning and change management
```

---

## 17. Risks

### R-ARCH-001 - Overengineering

Mitigation:

Build by vertical slices and avoid abstractions until there is a real recurring problem.

### R-ARCH-002 - Learning and Assessment coupling

Mitigation:

Assessment produces evidence; Learning owns progress transitions.

### R-ARCH-003 - Agent logic duplicating Learning Engine

Mitigation:

Agents consume learning use cases and knowledge sources; they do not replace domain rules.

### R-ARCH-004 - Database drift

Mitigation:

Apply ADR-002: Alembic first, SQL snapshot second, data dictionary third.

### R-ARCH-005 - Frontend business logic drift

Mitigation:

Frontend owns experience and feedback; backend owns rules.

### R-ARCH-006 - MCP sprawl

Mitigation:

Every MCP must document purpose, domain, owner, version and measurable value.

---

## 18. Official Recommendation

OLI must continue as:

```text
Modular Evolutionary Monolith
+ Clean Architecture
+ Lightweight DDD by bounded context
+ Incremental vertical slices
+ Traceability from Panel to Table
+ AI as a learning assistant capability
```

The correct evolution is not to add more complexity. The correct evolution is to preserve clarity, separation of responsibilities, traceability and learning value while the product grows.
