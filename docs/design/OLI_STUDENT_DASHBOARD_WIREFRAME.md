# OLI Student Dashboard — Wireframe & Visual Specification

## Layout Conceptual

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  StudentHeader                                                    ┃
┃  [Logo] [Dashboard] | [Student Name] [Status] [Settings] [Logout]┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
┌──────────────────┬──────────────────────────────────────────────┐
│  StudentSidebar  │                  Main Content                │
│  [Inicio]        ├──────────────────────────────────────────────┤
│  [Agentes]       │  StudentHero                                  │
│  [Rutas]         │  [Ruta Activa: Python Fundamentals]          │
│  [Progreso]      │  [3 de 8 competencias dominadas]             │
│  [Ejercicios]    ├──────────────────────────────────────────────┤
│  [Evaluación]    │  MetricsPanel (4 KPIs)                       │
│  [Conocimiento]  │  [Dominadas: 5] [En Prog: 2] [Refuerzo: 1]   │
│                  ├──────────────────────────────────────────────┤
│                  │  AgentSelection (3 agents)                    │
│                  │  [Programación] [Ciberseguridad] [Cloud]      │
│                  ├──────────────────────────────────────────────┤
│                  │  ProgressOverview (Competencias)              │
│                  │  [Var] [Cond] [Loops] [Functions] ...         │
│                  ├──────────────────────────────────────────────┤
│                  │  NextStep | Diagnostic (2 cols)               │
│                  ├──────────────────────────────────────────────┤
│                  │  Exercises | Feedback (2 cols)                │
│                  └──────────────────────────────────────────────┘
└──────────────────┘
```

---

## Component Detailing

### 1. StudentHeader

**Contenido:**
- Logo + "Dashboard" (izquierda)
- Nombre del estudiante + status badge + settings + logout (derecha)
- Status badge: "Backend: Connected ✓" (en verde si backend OK)

**Colores:**
- Fondo: Primary-50 (azul muy claro)
- Texto: Primary-950 (azul oscuro)
- Logo: Primary-800

**Dimensiones:**
- Altura: 64px
- Padding: 16px 24px

---

### 2. StudentSidebar

**Navegación:**
```
├── [⌂] Inicio (activo: Primary-800, fondo Primary-50)
├── [⚡] Agentes (hover: Primary-50)
├── [🗺] Rutas (hover: Primary-50)
├── [📊] Progreso (hover: Primary-50)
├── [📝] Ejercicios (hover: Primary-50)
├── [✓] Evaluación (hover: Primary-50)
└── [📚] Conocimiento (hover: Primary-50)
```

**Estilos:**
- Ancho: 250px (desktop), bottom bar (mobile)
- Fondo: Blanco
- Borde derecho: 1px gray-200
- Ícono + texto
- Hover: Fondo Primary-50, transición suave

---

### 3. StudentHero

**Contenido:**
```
┌─────────────────────────────────────────┐
│ ¡Hola, {studentName}!                   │
│                                         │
│ Estás aprendiendo:                      │
│ "Python Fundamentals"                   │
│                                         │
│ [Progreso: 3/8 competencias]            │
│ [████████░░░░░░░░░░░░ 37.5%]           │
│                                         │
│ [Siguiente: Variables y Tipos]          │
│ [Recomendación: 15 min de práctica]     │
│                                         │
│ [Continuar Ruta] [Ver Todas las Rutas] │
└─────────────────────────────────────────┘
```

**Colores:**
- Fondo: Gradiente sutil (Primary-50 → White)
- Texto título: Primary-950
- Barra de progreso: Primary-800

---

### 4. MetricsPanel

**Estructura (4 tarjetas):**

```
┌─────────────┬─────────────┬─────────────┬─────────────┐
│   ✓ 5      │   ⏳ 2      │   ⚠ 1       │   📋 12     │
│ Dominadas   │ En Progreso │ Refuerzo    │ Evidencias  │
└─────────────┴─────────────┴─────────────┴─────────────┘
```

**Colores por métrica:**
1. Dominadas: Success (verde)
2. En Progreso: Primary (azul)
3. Refuerzo: Warning (ámbar)
4. Evidencias: Primary (azul)

---

### 5. AgentSelectionPanel

**Estructura (3 tarjetas):**

```
┌──────────────────┬──────────────────┬──────────────────┐
│                  │                  │                  │
│  [Code Icon]     │ [Shield Icon]    │  [Cloud Icon]    │
│                  │                  │                  │
│ Programación     │ Ciberseguridad   │ Cloud Computing  │
│                  │                  │                  │
│ Python           │ OWASP            │ Docker           │
│ Algoritmos       │ SQL Injection    │ Kubernetes       │
│ Lógica           │ Seguridad Web    │ AWS              │
│                  │                  │                  │
│ [Explorar]       │ [Explorar]       │ [Explorar]       │
│                  │                  │                  │
└──────────────────┴──────────────────┴──────────────────┘
```

**Colores:**
- Programación: Primary (azul)
- Ciberseguridad: Warning (ámbar, porque implica seguridad/alerta)
- Cloud: Cyan (#06b6d4)

---

### 6. ProgressOverviewPanel

**Estructura (Grid de competencias):**

```
┌──────────────────────────────────────────────────────┐
│ Competencias por Ruta                                │
├──────────────┬──────────────┬──────────────┬─────────┤
│ Var          │ Condicional  │ Loops        │ Funciones
│ ✓ Dominado   │ ⏳ 65%       │ ⚠ Refuerzo   │ ○ No ini
├──────────────┼──────────────┼──────────────┼─────────┤
│ Strings      │ Lists        │ Dicts        │ Files
│ ⏳ 45%       │ ○ No ini     │ ⏳ 80%       │ ○ No ini
└──────────────┴──────────────┴──────────────┴─────────┘
```

**Por competencia (tarjeta individual):**
```
┌─────────────────────────┐
│ Variables y Tipos       │
│                         │
│ Dominado ✓              │
│ [████████████] 100%     │
│                         │
│ 5 competencias | 3 days │
│ BASIC | 🔹🔹🔹         │
│                         │
│ [Ver Progreso]          │
└─────────────────────────┘
```

Estados de color:
- Dominado: Success (verde) + verde bg
- En Progreso: Primary (azul) + azul bg
- Refuerzo: Warning (ámbar) + ámbar bg
- No iniciado: Gray (gris) + gray bg

---

### 7. NextStepPanel

**Contenido:**

```
┌────────────────────────────┐
│ Siguiente Paso             │
│                            │
│ 📌 Recomendación Activa    │
│ "Variables y Tipos"        │
│                            │
│ Nivel: Introducción        │
│ Tiempo Estimado: 20 min    │
│                            │
│ [Comenzar] [Ver Detalle]   │
└────────────────────────────┘
```

**Colores:**
- Fondo: Primary-50
- Texto: Primary-950
- Botón: Primary-800

---

### 8. DiagnosticPanel

**Contenido:**

```
┌──────────────────────────────┐
│ Tu Diagnóstico              │
│                              │
│ Nivel Inicial: Principiante  │
│ Evaluación: Pendiente        │
│                              │
│ Fortalezas:                  │
│ • Lógica computacional       │
│ • Pensamiento estructurado   │
│                              │
│ Áreas de Refuerzo:           │
│ • Algoritmos avanzados       │
│ • Optimización               │
│                              │
│ [Hacer Diagnóstico]          │
└──────────────────────────────┘
```

---

### 9. ExercisesPanel

**Contenido:**

```
┌────────────────────────────────────┐
│ Ejercicios Recomendados            │
│                                    │
│ 1. Declare 5 variables             │
│    Nivel: Fácil | 5 min            │
│    [Iniciar]                       │
│                                    │
│ 2. Operadores lógicos              │
│    Nivel: Fácil | 8 min            │
│    [Iniciar]                       │
│                                    │
│ 3. If-else básico                  │
│    Nivel: Medio | 10 min           │
│    [Iniciar]                       │
│                                    │
│ [Ver Todos los Ejercicios]         │
└────────────────────────────────────┘
```

---

### 10. FeedbackPanel

**Contenido:**

```
┌────────────────────────────────┐
│ Retroalimentación              │
│                                │
│ 👍 Buen progreso en Variables  │
│    3 competencias dominadas en  │
│    4 días. Mantén el ritmo.     │
│                                │
│ 📌 Siguiente área de enfoque   │
│    Funciones avanzadas         │
│    Requiere mayor profundidad   │
│                                │
│ 🎯 Sugerencia                  │
│    Practica 30 min diarios      │
│    para mantener la racha.      │
└────────────────────────────────┘
```

---

## Mobile Responsive (< 640px)

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ StudentHeader             ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━┛

┌────────────────────────────┐
│  StudentHero (full width)  │
├────────────────────────────┤
│  MetricsPanel (2x2 grid)   │
├────────────────────────────┤
│  AgentPanel (1 col stack)  │
├────────────────────────────┤
│  ProgressOverview (1 col)  │
├────────────────────────────┤
│  NextStep (full width)     │
├────────────────────────────┤
│  Diagnostic (full width)   │
├────────────────────────────┤
│  Exercises (full width)    │
├────────────────────────────┤
│  Feedback (full width)     │
└────────────────────────────┘

┏━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ StudentSidebar (bottom bar)┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

---

## Tablet Responsive (641px - 1100px)

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ StudentHeader                      ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

┌──────────────┬──────────────────────┐
│  Sidebar     │  StudentHero         │
│  (200px)     │  (full width right)  │
│              ├──────────────────────┤
│              │  MetricsPanel (2x2)  │
│              ├──────────────────────┤
│              │  AgentPanel (1 col)  │
│              ├──────────────────────┤
│              │  ProgressOverview    │
│              ├──────────────────────┤
│              │  NextStep | Diag     │
│              ├──────────────────────┤
│              │  Exercises | Feedback│
└──────────────┴──────────────────────┘
```

---

## Desktop Responsive (> 1100px)

Mantener el layout completo como en wireframe original.

---

## Notas de Implementación

1. **Animaciones suaves:** Transiciones de 200-300ms en hover/active
2. **Loading states:** Skeleton loaders para datos async
3. **Error states:** Mensajes claros con icono + texto
4. **Empty states:** Imágenes o íconos para secciones sin datos
5. **Accesibilidad:** `aria-label`, `role`, `aria-live` donde sea necesario
6. **Performance:** Lazy load de imágenes, code splitting por módulo
