# ADR-020: Professional Student Dashboard Redesign

## Estado

**Propuesto**

## Contexto

### Problema

El dashboard de estudiante actual (`PNL_DASHBOARD_STUDENT`) presenta varios problemas de experiencia:

1. **Paneles desorganizados** — múltiples secciones sin jerarquía clara
2. **Falta de intuitividad** — el estudiante no entiende en 10 segundos dónde está ni qué debe hacer
3. **Visual poco invitante** — colores y distribución no motivan el aprendizaje
4. **Rendimiento percibido bajo** — diseño monolítico, N+1 queries, CSS pesado
5. **Experiencia de usuario poco agradable** — interfaz confusa, no guía el aprendizaje

### Objetivo

Rediseñar `PNL_DASHBOARD_STUDENT` como un dashboard educativo profesional que:
- Sea intuitivo (comprensión en < 10 segundos)
- Sea visualmente atractivo (invite a aprender)
- Sea performante (sin N+1, CSS optimizado)
- Siga Clean Architecture (modularidad, separación de concerns)
- Mantenga coherencia con visión pedagógica de OLI

---

## Decisión

Se redeseña `PNL_DASHBOARD_STUDENT` con los siguientes principios:

### 1. Arquitectura Pedagógica — "Learning First"

El dashboard debe comunicar el flujo de aprendizaje OLI:

```
Diagnóstico → Ruta Personalizada → Agentes Especializados → Práctica → Progreso → Recomendación
```

Cada elemento UI debe responder a una pregunta del estudiante:

| Pregunta | Ubicación UI | Componente |
|----------|-------------|-----------|
| ¿Dónde estoy? | Header/Hero | Nombre, nivel, estado |
| ¿Qué estoy aprendiendo? | Panel Central | Ruta activa + competencias |
| ¿Qué agentes me pueden ayudar? | Sidebar + Panel Agentes | Programación, Ciberseguridad, Cloud |
| ¿Cuál es mi progreso? | Tarjetas Progreso | Métricas por competencia |
| ¿Cuál es mi siguiente paso? | Next Step Panel | Recomendación accionable |
| ¿Cómo practico? | Ejercicios Panel | Listado de ejercicios recomendados |

### 2. Arquitectura UI — Modularidad Estricta

```
StudentDashboard (Orquestador)
├── StudentSidebar (Navegación principal)
├── StudentHeader (Estudiante + Estado)
├── StudentHero (Presentación de ruta activa)
├── MetricsPanel (KPIs: competencias dominadas, en progreso, evidencias)
├── AgentSelectionPanel (3 agentes especializados)
├── ProgressOverviewPanel (Tarjetas de competencias con estados)
├── NextStepPanel (Recomendación + acción)
├── ExercisesPanel (Ejercicios recomendados)
├── DiagnosticPanel (Estado del diagnóstico inicial)
├── FeedbackPanel (Retroalimentación pedagógica)
└── AssessmentPanel (Evaluación con respuestas/feedback)
```

Cada componente:
- Es responsable de 1 sección
- Recibe datos via props
- No contiene lógica de negocio
- Es independently testeable

### 3. Visión Visual — Profesional & Educativo

**Paleta de colores:**
- Fondo: Blanco o gris muy claro (`#f8f9fa`, `#ffffff`)
- Primario: Azul profundo (`#003f87`, `#0052cc`)
- Secundario: Slate grisáceo (`#64748b`, `#475569`)
- Acentos: Lavanda suave (`#e9ecef`, `#ddd6fe`), Verde menta (`#d1fae5`, `#10b981`), Cyan controlado (`#cffafe`, `#06b6d4`)
- Texto: Gris oscuro (`#1f2937`, `#374151`)

**Tipografía:**
- Headline: `Inter` Bold, 28-32px
- Body: `Inter` Regular, 14-16px
- Label: `Inter` Medium, 12-13px

**Componentes:**
- Tarjetas: Borde suave, sombra sutil (`box-shadow: 0 1px 3px rgba(0,0,0,0.05)`)
- Botones: Relleno o outline, transición suave
- Bordes: `border-radius: 8px` (suave, no redondeado)
- Espaciado: Sistema consistente (8px, 16px, 24px, 32px)

**Principios UX:**
- Reducir carga cognitiva: máx 3 secciones visibles sin scroll
- Información jerárquica: lo más importante arriba
- Feedback visual: estados claros, hover efectos
- Accesibilidad: contraste WCAG AA, navegación keyboard-friendly
- Responsive: mobile-first, adaptable a tablet y desktop

### 4. Flujo de Datos — Eficiencia

Endpoints consumidos:
```
GET /api/v1/identity/users/me              → Perfil del estudiante
GET /api/v1/learning/users/{id}/paths      → Rutas personalizadas
GET /api/v1/learning/users/{id}/diagnostic-summary    → Diagnóstico
GET /api/v1/learning/users/{id}/next-step-recommendation → Siguiente paso
GET /api/v1/learning/paths/{id}/details    → Competencias ordenadas
GET /api/v1/learning/paths/{id}/progress   → Progreso por ruta
GET /api/v1/assessment/exercises?competence_id=...  → Ejercicios (sin N+1)
```

Sin N+1: Todo se carga en paralelo o en cascadas controladas.

---

## Alternativas Consideradas

### Alternativa 1: Rediseño UI sin cambios arquitectónicos
- **Ventaja:** Rápido, bajo riesgo
- **Desventaja:** No resuelve N+1, no mejora modularidad
- **Rechazada:** Insuficiente para resolver problemas de rendimiento

### Alternativa 2: Reescribir completamente desde cero
- **Ventaja:** Libertad total
- **Desventaja:** Riesgo alto, tiempo, pérdida de funcionalidad existente
- **Rechazada:** Viola principio KISS

### Alternativa 3: Evolucionar gradualmente (ELEGIDA)
- **Ventaja:** Bajo riesgo, mantiene funcionalidad, mejora incremental
- **Desventaja:** Más lento
- **Seleccionada:** Alineada con "Learning First Architecture"

---

## Implementación

### Fase 1: Diseño Visual con Stitch (1-2 horas)
1. Generar referencias visuales completas con Stitch MCP
2. Documentar sistema de diseño (colores, tipografía, componentes)
3. Obtener feedback visual antes de codear

### Fase 2: Refactorización Backend (N+1) (2-3 horas)
1. Batch endpoint para evaluaciones
2. Optimizar queries de auth
3. Verificar índices

### Fase 3: Refactorización Frontend (6-8 horas)
1. Reescribir CSS modular
2. Descomponer `AssessmentPanel` y `useStudentDashboardData`
3. Implementar nuevos componentes
4. Tests unitarios

### Fase 4: Validación (2-3 horas)
1. `npm run build` sin errores
2. Tests unitarios pasan
3. No hay regresiones visuales
4. Performance mejorado

---

## Riesgos y Mitigaciones

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|-------------|---------|------------|
| Regresión visual en mobile | Media | Medio | Tests en mobile, screenshots antes/después |
| Componentes demasiado complejos aún | Media | Bajo | Revisar descomposición, tests |
| N+1 parcialmente no resuelto | Baja | Medio | Análisis previo, benchmarking |
| Tiempo excesivo | Baja | Medio | Time-boxing por fase |

---

## Criterios de Éxito

1. ✅ Dashboard intuitivo (comprensión en < 10 segundos)
2. ✅ Visualmente profesional y atractivo
3. ✅ Componentes modulares y testables
4. ✅ N+1 eliminado
5. ✅ CSS reducido de 2,143 a < 1,500 líneas
6. ✅ Tests de componentes críticos
7. ✅ Build exitoso
8. ✅ Sin regresiones funcionales

---

## Impacto en Otras ADRs

- **ADR-004** (Blueprint): Este rediseño refuerza la modularidad del blueprint
- **ADR-005** (Learning Integration): Mejora la integración visual
- **ADR-019** (Code Splitting): Aprovecha route-level splitting

---

## Notas

Este ADR es la base para un redesign profesional que marca la transición de OLI de "producto funcional" a "producto educativo profesional".
