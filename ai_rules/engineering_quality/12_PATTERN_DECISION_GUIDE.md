# OpenCode Learning Intelligence (OLI)

# 12_PATTERN_DECISION_GUIDE.md

## Pattern Decision Framework

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Guía de Selección de Patrones

---

# 1. PROPÓSITO

Este documento define cuándo utilizar patrones de diseño dentro de OLI.

Los patrones son herramientas.

No objetivos.

---

# 2. REGLA SUPREMA

```text
Problema
↓
Análisis
↓
Patrón
```

Nunca:

```text
Patrón
↓
Buscar problema
```

---

# 3. PROTOCOLO DE DECISIÓN

Antes de aplicar un patrón responder:

1. ¿Qué problema existe?
2. ¿Es recurrente?
3. ¿Es suficientemente complejo?
4. ¿La solución simple es insuficiente?
5. ¿Qué beneficio aporta el patrón?

---

# 4. STRATEGY

Usar cuando:

Existen múltiples algoritmos intercambiables.

Ejemplo:

* Motor de recomendaciones.
* Estrategias de aprendizaje.
* Evaluaciones adaptativas.

---

# 5. FACTORY

Usar cuando:

La creación de objetos depende del contexto.

Ejemplo:

* Creación de agentes IA.
* Creación de evaluaciones.

---

# 6. ADAPTER

Usar cuando:

Se integra software externo.

Ejemplo:

* MCPs.
* APIs externas.
* Modelos IA.

---

# 7. FACADE

Usar cuando:

Un sistema es demasiado complejo para el consumidor.

Ejemplo:

* Integraciones IA.
* Orquestación de servicios.

---

# 8. REPOSITORY

Usar cuando:

Se necesita aislar dominio de persistencia.

Aplicación recomendada:

Todos los dominios principales.

---

# 9. OBSERVER / EVENT

Usar cuando:

Múltiples módulos reaccionan a eventos.

Ejemplo:

* Progreso de aprendizaje.
* Finalización de cursos.
* Emisión de certificados.

---

# 10. COMMAND

Usar cuando:

Una acción debe encapsularse y ejecutarse posteriormente.

Ejemplo:

* Tareas programadas.
* Procesamiento asíncrono.

---

# 11. ANTI-PATRONES

Evitar:

* Singleton innecesario.
* Factory sin necesidad.
* Interfaces vacías.
* Patrones por moda.

---

# 12. DEFINICIÓN DE ÉXITO

El mejor patrón es:

El que resuelve el problema con la menor complejidad posible.