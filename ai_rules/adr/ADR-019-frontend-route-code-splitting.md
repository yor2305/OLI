# ADR-019: Frontend Route-Level Code Splitting

# OpenCode Learning Intelligence (OLI)

## ADR-019

**Fecha:** 2026-06-02

**Estado:** Propuesto

**Decisor:** Arquitecto Senior

---

## 1. CONTEXTO

Todo el frontend (210KB JS) se carga eagerly en cada visita. El código de admin se envía a estudiantes y viceversa. No existe code splitting por ruta.

## 2. DECISIÓN

Aplicar `React.lazy()` + `<Suspense>` en `AppRouter.jsx` para las 3 rutas principales:

```jsx
const LoginPage = lazy(() => import('./modules/auth/pages/LoginPage'));
const StudentDashboard = lazy(() => import('./modules/learning/pages/StudentDashboard'));
const AdminDashboard = lazy(() => import('./modules/admin/pages/AdminDashboard'));
```

## 3. ALTERNATIVAS

| Alternativa | Ventaja | Desventaja | Selección |
|------------|---------|------------|-----------|
| A: React.lazy por ruta | Simple, impacto inmediato | Loading state entre rutas | **SELECCIONADA** |
| B: Bundle analyzer + manual splitting | Más control | Más trabajo, más complejidad | Rechazada |
| C: No cambiar | Sin cambios | Mantiene bundling monolítico | Rechazada |

## 4. CONSECUENCIAS

- Positivo: ~30-40% reducción en JS inicial para estudiantes
- Positivo: Admin code solo se carga cuando se visita /admin
- Positivo: Mejor caching por chunk
- Negativo: Requiere componente Suspense con loading state
- Negativo: Pequeño delay en primera visita a cada ruta (chunk load)
