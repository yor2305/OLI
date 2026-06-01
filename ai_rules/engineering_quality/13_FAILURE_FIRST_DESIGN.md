# OpenCode Learning Intelligence (OLI)

# 13_FAILURE_FIRST_DESIGN.md

## Failure First Design

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Diseño Orientado a Fallos

---

# 1. PROPÓSITO

Este documento establece que toda solución dentro de OLI deberá diseñarse asumiendo que eventualmente fallará.

El objetivo no es evitar todos los fallos.

El objetivo es:

* Detectarlos.
* Contenerlos.
* Recuperarse.
* Aprender de ellos.

---

# 2. PRINCIPIO FUNDAMENTAL

Nunca preguntar:

¿Cómo funciona cuando todo sale bien?

Preguntar:

¿Qué ocurre cuando algo sale mal?

---

# 3. PREGUNTAS OBLIGATORIAS

Antes de implementar:

1. ¿Qué puede fallar?
2. ¿Cómo se detecta?
3. ¿Cómo se registra?
4. ¿Cómo se recupera?
5. ¿Cómo se audita?
6. ¿Cómo afecta al usuario?

---

# 4. NIVELES DE FALLO

## Nivel 1

Error local.

Ejemplo:

Validación incorrecta.

Impacto:

Mínimo.

---

## Nivel 2

Fallo funcional.

Ejemplo:

Endpoint indisponible.

Impacto:

Moderado.

---

## Nivel 3

Fallo sistémico.

Ejemplo:

Base de datos caída.

Impacto:

Alto.

---

# 5. AISLAMIENTO

Todo módulo deberá:

* Fallar de forma independiente.
* Evitar propagación.
* Limitar impacto.

---

# 6. OBSERVABILIDAD

Todo fallo deberá generar:

* Log.
* Contexto.
* Trazabilidad.
* Diagnóstico.

Si un fallo no puede observarse:

No puede gestionarse.

---

# 7. RECUPERACIÓN

Toda solución crítica deberá considerar:

* Reintentos.
* Timeouts.
* Fallbacks.
* Recuperación controlada.

---

# 8. AUDITORÍA

Todo fallo relevante deberá responder:

* Qué ocurrió.
* Cuándo ocurrió.
* Por qué ocurrió.
* Cómo se resolvió.

---

# 9. FAILURE REVIEW

Después de incidentes importantes:

1. Analizar causa raíz.
2. Corregir proceso.
3. Corregir diseño.
4. Corregir documentación.
5. Actualizar aprendizaje.

---

# 10. DEFINICIÓN DE ÉXITO

Un sistema exitoso no es aquel que nunca falla.

Un sistema exitoso es aquel que:

* Detecta fallos rápidamente.
* Limita impacto.
* Se recupera rápidamente.
* Aprende continuamente.