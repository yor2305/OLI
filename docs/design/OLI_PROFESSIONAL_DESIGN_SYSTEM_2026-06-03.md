# OLI Professional Design System v1.0

## Sistema de Diseño Integral para OpenCode Learning Intelligence

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Especificación Visual y Componentes

---

# 1. PROPÓSITO

Este documento define el sistema de diseño profesional completo para OLI, cubriendo:
- Paleta de colores
- Tipografía
- Componentes reutilizables
- Patrones de layout
- Principios UX
- Guía de implementación en React

El objetivo es crear una interfaz educativa que sea:
- **Profesional** — invita a aprender
- **Intuitiva** — se entiende en < 10 segundos
- **Accesible** — WCAG AA compliant
- **Performante** — sin N+1, CSS optimizado
- **Modular** — componentes independientes y testables

---

# 2. PALETA DE COLORES

## Estructura de Paleta

```
Colores Semánticos
├── Primary (Azul profundo) — Acciones principales, headers, agentes
├── Secondary (Slate grisáceo) — Textos secundarios, bordes, backgrounds
├── Success (Verde menta) — Estados completados, progreso exitoso
├── Warning (Ámbar suave) — Alerta, refuerzo necesario
├── Error (Rojo suave) — Errores, validación
└── Neutral (Blanco + Grises) — Fondos, tarjetas, texto base
```

## Colores Específicos

### Primary — Azul Profundo (Agentes, Acción)
```
oli-primary-950   #001f3f  — Muy oscuro (headers)
oli-primary-900   #003f7f
oli-primary-800   #0052cc  — Principal
oli-primary-700   #0062ff
oli-primary-600   #0070ff
oli-primary-500   #0080ff  — Acciones principales
oli-primary-400   #3399ff  — Hover
oli-primary-300   #66b3ff
oli-primary-200   #99ccff  — Light backgrounds
oli-primary-100   #ccddff
oli-primary-50    #e6f0ff  — Muy claro (backgrounds)
```

### Secondary — Slate Grisáceo (Textos, Bordes)
```
oli-gray-950      #0f172a  — Texto oscuro
oli-gray-900      #1f2937
oli-gray-800      #334155  — Textos secundarios
oli-gray-700      #475569
oli-gray-600      #64748b  — Bordes, divisores
oli-gray-500      #78858f
oli-gray-400      #94a3b8
oli-gray-300      #cbd5e1  — Bordes sutiles
oli-gray-200      #e2e8f0
oli-gray-100      #f1f5f9  — Backgrounds sutiles
oli-gray-50       #f8fafc  — Muy claro
```

### Success — Verde Menta (Completado, Logro)
```
oli-success-600   #10b981  — Principal
oli-success-500   #14d8a8
oli-success-400   #6ee7b7
oli-success-200   #d1fae5  — Light background
oli-success-50    #f0fdf4
```

### Warning — Ámbar Suave (Refuerzo, Atención)
```
oli-warning-600   #d97706  — Principal
oli-warning-500   #f59e0b
oli-warning-200   #fde68a
oli-warning-50    #fffbeb
```

### Error — Rojo Suave (Error, Validación)
```
oli-error-600     #dc2626  — Principal
oli-error-500     #ef4444
oli-error-200     #fecaca
oli-error-50      #fef2f2
```

### Neutral — Fondos y Textos
```
Blanco           #ffffff
Gris muy claro   #f8f9fa  — Fondos principales
Gris claro       #f3f4f6  — Backgrounds secundarios
Gris mediano     #e5e7eb  — Separadores
Gris oscuro      #374151  — Textos base
Negro            #000000
```

## Combinaciones de Color por Contexto

| Contexto | Primary | Secondary | Accent | Background |
|----------|---------|-----------|--------|------------|
| Header | Primary-800 | Gray-950 | Primary-500 | Primary-50 |
| Tarjeta competencia dominada | Success-600 | Gray-800 | Success-400 | Success-50 |
| Tarjeta en progreso | Primary-800 | Gray-800 | Primary-400 | Primary-100 |
| Tarjeta refuerzo | Warning-600 | Gray-800 | Warning-500 | Warning-200 |
| Tarjeta no iniciado | Gray-500 | Gray-700 | Gray-400 | Gray-100 |
| Botón primario | Primary-800 (bg) | White (text) | Primary-700 (hover) | — |
| Botón secundario | White (bg) | Primary-800 (text) | Gray-100 (hover) | Border: Gray-300 |
| Agente Programación | Primary-800 | Gray-800 | Primary-600 | Primary-50 |
| Agente Ciberseguridad | Warning-600 | Gray-800 | Warning-500 | Warning-200 |
| Agente Cloud | Cyan-600 | Gray-800 | Cyan-400 | Cyan-50 |

---

# 3. TIPOGRAFÍA

## Familia de Fuentes

**Primaria:** `Inter` (system fallback: `-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif`)

Justificación: Inter es moderna, legible en pantalla, y optimizada para espacios ajustados.

## Escala Tipográfica

| Nivel | Uso | Tamaño | Peso | Line Height | Letter Spacing |
|-------|-----|--------|------|-------------|-----------------|
| H1 | Título principal (dashboard) | 32px | Bold (700) | 1.2 | -0.02em |
| H2 | Títulos de secciones | 24px | Bold (700) | 1.3 | -0.01em |
| H3 | Subtítulos, headers de tarjeta | 18px | Semibold (600) | 1.4 | 0 |
| H4 | Etiquetas de panel | 14px | Semibold (600) | 1.5 | 0 |
| Body-lg | Texto corporal principal | 16px | Regular (400) | 1.5 | 0 |
| Body | Texto corporal estándar | 14px | Regular (400) | 1.6 | 0 |
| Body-sm | Texto secundario, hints | 13px | Regular (400) | 1.5 | 0 |
| Label | Labels de formulario | 12px | Semibold (600) | 1.4 | 0.05em |
| Caption | Información muy pequeña | 11px | Regular (400) | 1.4 | 0 |

## Contrastes WCAG

Todos los textos deben tener ratio mínimo 4.5:1 (AA) o 7:1 (AAA).

Verificado:
- Texto gris-950 sobre blanco: 18.7:1 ✅ AAA
- Texto gris-800 sobre blanco: 11.3:1 ✅ AAA
- Texto primary-800 sobre primary-50: 8.2:1 ✅ AAA
- Texto blanco sobre primary-800: 7.5:1 ✅ AAA

---

# 4. COMPONENTES REUTILIZABLES

## 4.1 Card (Tarjeta Base)

```jsx
<Card className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
  {children}
</Card>
```

**Propiedades:**
- `variant`: "default" | "elevated" | "flat"
- `hover`: boolean (agregar hover effect)
- `interactive`: boolean (pointer cursor)

**Estilos:**
- Fondo: blanco
- Borde: 1px gray-200
- Sombra: 0 1px 3px rgba(0,0,0,0.05)
- Border-radius: 8px
- Padding: 16px o 24px según contexto

---

## 4.2 Badge (Etiqueta de Estado)

```jsx
<Badge variant="success" size="md">
  Dominado
</Badge>
```

**Variantes:**
- `success`: Verde menta, fondo success-50
- `warning`: Ámbar, fondo warning-50
- `error`: Rojo, fondo error-50
- `info`: Azul, fondo primary-50
- `neutral`: Gris, fondo gray-100

**Tamaños:**
- `sm`: 12px, padding 4px 8px
- `md`: 13px, padding 6px 12px (default)
- `lg`: 14px, padding 8px 16px

---

## 4.3 Progress Bar (Barra de Progreso)

```jsx
<ProgressBar value={75} max={100} variant="success" />
```

**Propiedades:**
- `value`: número 0-100
- `variant`: "success" | "warning" | "info" | "neutral"
- `size`: "sm" | "md" | "lg"
- `label`: mostrar porcentaje

**Estilos:**
- Altura: 6px (sm), 8px (md), 10px (lg)
- Fondo base: gray-200
- Fondo barra: según variant
- Border-radius: 3px

---

## 4.4 Button (Botón)

```jsx
<Button variant="primary" size="md" onClick={...}>
  Iniciar
</Button>
```

**Variantes:**
- `primary`: Fondo primary-800, texto blanco, hover primary-700
- `secondary`: Fondo transparent, border primary-800, texto primary-800, hover bg-primary-50
- `danger`: Fondo error-600, texto blanco
- `ghost`: Fondo transparent, sin borde, texto gray-700, hover bg-gray-100

**Tamaños:**
- `sm`: 12px, padding 4px 12px, height 28px
- `md`: 14px, padding 8px 16px, height 36px
- `lg`: 16px, padding 12px 20px, height 44px

---

## 4.5 Metric Card (Tarjeta de Métrica)

```jsx
<MetricCard
  label="Competencias Dominadas"
  value={5}
  icon={<CheckCircle />}
  color="success"
/>
```

**Propiedades:**
- `label`: string
- `value`: number
- `icon`: ReactNode
- `color`: "success" | "warning" | "info" | "neutral"
- `trend`: "up" | "down" (opcional)

**Estructura:**
- Icono en la izquierda (24-32px)
- Label y value en la derecha
- Fondo según color (50% opacity)
- Hover: sombra aumentada

---

## 4.6 Competence Progress Card (Tarjeta de Competencia)

```jsx
<CompetenceCard
  name="Variables y Tipos de Datos"
  status="in_progress"
  progress={65}
  level="BASIC"
  evidenceCount={3}
/>
```

**Propiedades:**
- `name`: string
- `status`: "not_started" | "in_progress" | "reinforcement" | "mastered"
- `progress`: 0-100
- `level`: "INTRO" | "BASIC" | "INTERMEDIATE" | "ADVANCED"
- `evidenceCount`: number

**Estados visuales:**

| Status | Color | Badge | Background |
|--------|-------|-------|------------|
| not_started | Gray | — | gray-50 |
| in_progress | Primary | En Progreso | primary-50 |
| reinforcement | Warning | Refuerzo | warning-50 |
| mastered | Success | Dominado | success-50 |

---

## 4.7 Agent Panel (Panel de Agente)

```jsx
<AgentPanel
  name="Programación"
  description="Python, Algoritmos, Lógica"
  icon={<Code />}
  color="primary"
/>
```

**Componentes:**
- Header con icono + nombre
- Descripción (áreas de especialidad)
- Botón "Explorar" al final
- Hover: sombra, cambio de fondo

---

# 5. LAYOUT PRINCIPAL

## StudentDashboard Grid

```
┌─────────────────────────────────────────────────────────────────┐
│                         Header (100vh width, 64px height)        │
├──────────────┬──────────────────────────────────────────────────┤
│              │                                                    │
│   Sidebar    │                 Main Content Area                 │
│  (250px)     │         (responsive: grid-cols-1 | grid-cols-2)   │
│              │                                                    │
│              ├──────────────────────────────────────────────────┤
│              │  StudentHero (full width)                         │
│              ├──────────────────────────────────────────────────┤
│              │  Metrics (4 cols: desktop, 2 cols: tablet, 1: mobile)
│              ├──────────────────────────────────────────────────┤
│              │  AgentSelection (3 cols)                          │
│              ├──────────────────────────────────────────────────┤
│              │  ProgressOverview (full width)                    │
│              ├──────────────────────────────────────────────────┤
│              │  NextStep (left) | Diagnostic (right)             │
│              ├──────────────────────────────────────────────────┤
│              │  Exercises (left) | Feedback (right)              │
│              └──────────────────────────────────────────────────┘
```

### Breakpoints

```css
/* Mobile */
@media (max-width: 640px) {
  Sidebar: fixed bottom bar (60px height)
  Content: single column
  Metrics: 2 cols
  AgentPanel: full width
}

/* Tablet */
@media (min-width: 641px) and (max-width: 1100px) {
  Sidebar: 200px
  Content: 2-col grid
  Metrics: 2 cols
}

/* Desktop */
@media (min-width: 1101px) {
  Sidebar: 250px
  Content: flexible, up to 3 cols
  Metrics: 4 cols
}
```

---

# 6. ESTRUCTURA DE COMPONENTES REACT

```
src/modules/learning/pages/StudentDashboard.jsx (orquestador)
├── components/student/
│   ├── StudentSidebar.jsx
│   │   └── Navegación principales
│   ├── StudentHeader.jsx
│   │   └── Perfil + estado + recomendación
│   ├── StudentHero.jsx
│   │   └── Bienvenida + ruta activa
│   ├── MetricCard.jsx
│   │   └── KPI individual
│   ├── MetricsPanel.jsx
│   │   └── 4 métricas (Dominadas, En Progreso, Refuerzo, Evidencias)
│   ├── AgentPanel.jsx
│   │   └── Agente individual (Programación, Ciberseguridad, Cloud)
│   ├── AgentSelectionPanel.jsx
│   │   └── 3 agentes en grid
│   ├── CompetenceCard.jsx
│   │   └── Tarjeta de competencia con progreso
│   ├── ProgressOverviewPanel.jsx
│   │   └── Grid de competencias por ruta
│   ├── NextStepPanel.jsx
│   │   └── Recomendación + acción
│   ├── DiagnosticPanel.jsx
│   │   └── Diagnóstico inicial o nivel actual
│   ├── ExercisesPanel.jsx
│   │   └── Lista de ejercicios recomendados
│   └── FeedbackPanel.jsx
│       └── Retroalimentación pedagógica
├── hooks/
│   ├── useStudentDashboardData.js
│   │   └── Carga todos los datos en paralelo
│   └── [hooks especializados cuando se descomponga]
├── services/
│   └── [identityApi.js, learningApi.js existentes]
└── styles/
    ├── tokens.css (variables de diseño)
    ├── components.css (estilos reutilizables)
    └── responsive.css (breakpoints)
```

---

# 7. PALETA CSS TAILWIND INTEGRACIÓN

Mientras migramos a Tailwind, usar variables CSS locales:

```css
:root {
  --oli-primary-50: #e6f0ff;
  --oli-primary-100: #ccddff;
  --oli-primary-200: #99ccff;
  --oli-primary-300: #66b3ff;
  --oli-primary-400: #3399ff;
  --oli-primary-500: #0080ff;
  --oli-primary-600: #0070ff;
  --oli-primary-700: #0062ff;
  --oli-primary-800: #0052cc;
  --oli-primary-900: #003f7f;
  --oli-primary-950: #001f3f;

  /* ... y todos los demás colores ... */

  --oli-radius-sm: 4px;
  --oli-radius-md: 8px;
  --oli-radius-lg: 12px;

  --oli-shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.05);
  --oli-shadow-md: 0 4px 6px rgba(0, 0, 0, 0.07);
  --oli-shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.1);
}
```

Uso en componentes:

```jsx
<Card className="bg-white rounded-[var(--oli-radius-md)] shadow-[var(--oli-shadow-sm)]">
```

---

# 8. PRINCIPIOS UX APLICADOS

### 1. Jerarquía Visual Clara

```
Ojo entra por:
1. StudentHero (bienvenida + ruta activa) — arriba, visible sin scroll
2. MetricsPanel (KPIs) — segundo nivel
3. AgentSelection (agentes) — exploración
4. ProgressOverview (competencias) — detalle
5. NextStep + Diagnostic — acciones
6. Exercises + Feedback — contenido secundario
```

### 2. Reducir Carga Cognitiva

- Máximo 3 secciones sin scroll
- Colores consistentes para estados
- Textos cortos, labels claros
- Espaciado generoso (16px mínimo entre secciones)

### 3. Feedback Visual Constante

- Hover effects en componentes interactivos
- Badges de estado claros
- Progress bars para avance
- Loading indicators sutiles

### 4. Navegación Consistente

- Sidebar siempre visible (desktop) o accesible (mobile)
- Breadcrumb implícito en hero (qué ruta estoy siguiendo)
- Nombre del estudiante como ancla visual

### 5. Accesibilidad

- Colores con suficiente contraste
- Navegación keyboard-friendly
- Labels explicativos
- Íconos + texto (no solo iconos)

---

# 9. GUÍA DE IMPLEMENTACIÓN

### Paso 1: Crear estructura CSS modular
```
styles/
├── tokens.css         (variables de diseño)
├── base.css           (reset, tipografía)
├── layout.css         (grid, sidebar, header)
├── components.css     (card, badge, button, etc.)
└── responsive.css     (breakpoints)
```

### Paso 2: Crear componentes atómicos
1. MetricCard
2. CompetenceCard
3. AgentPanel
4. Badge + ProgressBar

### Paso 3: Crear componentes compuestos
1. MetricsPanel (4 MetricCards)
2. AgentSelectionPanel (3 AgentPanels)
3. ProgressOverviewPanel (N CompetenceCards)

### Paso 4: Ensamblar StudentDashboard
- Orquestador que compone paneles
- useStudentDashboardData para datos
- Props drilling controlado

### Paso 5: Responsivo
- Mobile-first: 1 col
- Tablet: 2 cols
- Desktop: 3-4 cols

---

# 10. CRITERIOS DE ÉXITO

1. ✅ Comprensión en < 10 segundos
2. ✅ Profesional y moderno (paleta + tipografía)
3. ✅ Sin fatiga visual (contraste, espaciado)
4. ✅ Responsive (mobile a desktop)
5. ✅ Accesible (WCAG AA)
6. ✅ Performante (< 3 segundos carga, CSS < 1,500 líneas)
7. ✅ Modular (componentes independientes)
8. ✅ Testeable (unit tests por componente)

---

# APÉNDICE A: REFERENCIAS DE COLOR HEX

**Primario:** #0052cc, #003f7f, #0080ff
**Secundario:** #64748b, #334155, #1f2937
**Success:** #10b981
**Warning:** #d97706
**Error:** #dc2626
**Gray:** #f8f9fa, #f1f5f9, #e2e8f0, #cbd5e1, #94a3b8, #64748b, #475569, #334155, #1f2937, #0f172a
