# 02_INVIOLABLE_RULES.md

# OpenCode Learning Intelligence (OLI)

## Reglas Inviolables del Sistema

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Constitución Técnica del Proyecto

---

# 1. PROPÓSITO

Este documento define las reglas obligatorias que deberán respetar todos los componentes de OpenCode Learning Intelligence (OLI).

Estas reglas aplican a:

* Desarrolladores.
* Agentes IA.
* OpenCode.
* MCPs.
* Servicios.
* Arquitectura.
* Infraestructura.
* Base de datos.
* Frontend.
* Backend.

Ninguna decisión técnica podrá violar estas reglas.

---

# 2. REGLAS ARQUITECTÓNICAS (RA)

## RA-001

OLI se desarrollará inicialmente como un Monolito Modular Evolutivo.

## RA-002

Se prohíbe adoptar microservicios en las primeras versiones del sistema.

## RA-003

Toda funcionalidad deberá pertenecer claramente a una capa arquitectónica.

## RA-004

Se prohíbe mezclar lógica de negocio con presentación o infraestructura.

## RA-005

Toda decisión arquitectónica deberá favorecer mantenibilidad y evolución futura.

---

# 3. REGLAS DE DOMINIO (RD)

## RD-001

El dominio representa el corazón del sistema.

## RD-002

Las reglas de negocio deberán residir en el dominio o capa de aplicación.

## RD-003

El dominio no deberá depender de frameworks.

---

# 4. REGLAS BACKEND (RBE)

## RBE-001

FastAPI será el framework oficial del backend.

## RBE-002

Todo endpoint deberá estar documentado.

## RBE-003

Toda entrada deberá validarse mediante modelos.

## RBE-004

Se prohíbe implementar lógica compleja dentro de routers.

## RBE-005

Los servicios deberán ser reutilizables y desacoplados.

---

# 5. REGLAS FRONTEND (RFE)

## RFE-001

React será la tecnología oficial del frontend.

## RFE-002

Toda pantalla deberá tener un identificador único.

Ejemplo:

* PNL_AUTH_LOGIN
* PNL_AGENT_CHAT
* PNL_DASHBOARD_STUDENT

## RFE-003

Toda pantalla deberá estar documentada funcionalmente.

## RFE-004

Toda interacción deberá proporcionar feedback visual.

---

# 6. REGLAS DE BASE DE DATOS (RDB)

## RDB-001

Toda tabla deberá seguir la convención oficial.

Tipos:

* LIN_ → Operativas.
* HIS_ → Históricas.
* PAR_ → Parametrización.
* REF_ → Referencia.
* AUD_ → Auditoría.
* LOG_ → Logs técnicos.

## RDB-002

Toda tabla deberá estar documentada.

## RDB-003

Toda tabla deberá pertenecer a un diccionario de datos.

## RDB-004

Toda relación deberá estar justificada.

## RDB-005

No se crearán tablas sin propósito claramente definido.

---

# 7. REGLAS DE AGENTES (RAG)

## RAG-001

Todo agente deberá tener una responsabilidad claramente definida.

## RAG-002

Todo agente deberá ser desacoplado.

## RAG-003

Todo agente deberá poder evolucionar independientemente.

## RAG-004

Todo agente deberá documentar:

* Entradas.
* Salidas.
* Herramientas.
* MCPs.
* Restricciones.

## RAG-005

Ningún agente deberá depender exclusivamente de un LLM.

---

# 8. REGLAS MCP (RMCP)

## RMCP-001

Todo MCP deberá justificar su existencia.

## RMCP-002

Todo MCP deberá tener:

* Propósito.
* Responsable.
* Versión.
* Documentación.

## RMCP-003

No se integrarán MCPs únicamente por tendencia tecnológica.

## RMCP-004

Todo MCP deberá aportar valor medible.

---

# 9. REGLAS DE IA Y PROMPT ENGINEERING (RAI)

## RAI-001

Todo agente deberá cargar únicamente el contexto necesario.

## RAI-002

Todo prompt deberá definir:

* Rol.
* Objetivo.
* Contexto.
* Restricciones.
* Formato esperado.

## RAI-003

Se prohíben contextos monolíticos innecesariamente grandes.

## RAI-004

Se deberá optimizar el consumo de tokens.

## RAI-005

Se priorizará precisión sobre cantidad de contexto.

## RAI-006

Todo agente deberá resumir contexto cuando sea necesario.

---

# 10. REGLAS DE SEGURIDAD (RSEC)

## RSEC-001

Toda entrada deberá validarse.

## RSEC-002

Se aplicarán principios OWASP.

## RSEC-003

Se prohíbe almacenar secretos en código fuente.

## RSEC-004

Toda acción crítica deberá quedar auditada.

## RSEC-005

Los permisos deberán gestionarse mediante roles.

---

# 11. REGLAS DE INFRAESTRUCTURA (RINF)

## RINF-001

Docker será el estándar de despliegue.

## RINF-002

Toda infraestructura deberá ser reproducible.

## RINF-003

La arquitectura deberá ser Cloud Ready.

## RINF-004

Toda configuración deberá versionarse.

---

# 12. REGLAS DE RENDIMIENTO (RPER)

## RPER-001

Toda funcionalidad deberá considerar latencia.

## RPER-002

Las consultas deberán optimizarse.

## RPER-003

Se evitarán operaciones costosas innecesarias.

## RPER-004

El rendimiento deberá monitorearse continuamente.

---

# 13. REGLAS UX/UI (RUX)

## RUX-001

La experiencia de aprendizaje tiene prioridad sobre el diseño visual.

## RUX-002

La interfaz deberá ser intuitiva.

## RUX-003

Toda funcionalidad backend deberá tener experiencia frontend coherente.

## RUX-004

La interfaz deberá ser responsive.

## RUX-005

La navegación deberá ser clara y consistente.

---

# 14. REGLAS DE DOCUMENTACIÓN (RDOC)

## RDOC-001

Toda funcionalidad deberá documentarse.

## RDOC-002

Toda lógica crítica deberá documentarse.

## RDOC-003

Toda parametrización deberá documentarse.

## RDOC-004

Toda API deberá documentarse.

---

# 15. REGLAS DE TRAZABILIDAD (RTR)

## RTR-001

Toda funcionalidad deberá poder rastrearse.

Flujo obligatorio:

Panel → Endpoint → Servicio → Entidad → Tabla.

## RTR-002

Toda acción relevante deberá ser auditada.

---

# 16. REGLAS OPERATIVAS Y DE SOPORTE (ROPS)

## ROPS-001

Todo módulo deberá facilitar análisis de incidentes.

## ROPS-002

Todo flujo deberá poder reconstruirse.

## ROPS-003

Todo error deberá ser identificable.

## ROPS-004

Toda parametrización deberá tener guía operativa.

---

# 17. REGLAS DE CALIDAD Y TESTING (RQA)

## RQA-001

Toda funcionalidad crítica deberá probarse.

## RQA-002

Las pruebas deberán automatizarse cuando sea posible.

## RQA-003

Se deberán realizar pruebas de integración.

## RQA-004

Se deberán realizar pruebas de regresión.

---

# 18. REGLAS DEVOPS (RDEV)

## RDEV-001

Todo cambio deberá ser versionado.

## RDEV-002

Los despliegues deberán ser reproducibles.

## RDEV-003

La automatización tendrá prioridad sobre tareas manuales repetitivas.

---

# 19. REGLAS DE ESCALABILIDAD (RSCAL)

## RSCAL-001

Toda funcionalidad deberá diseñarse considerando crecimiento futuro.

## RSCAL-002

Se evitarán dependencias que dificulten la evolución del sistema.

## RSCAL-003

La arquitectura deberá permitir incorporar nuevos agentes y dominios sin reestructuración completa.

---

# 20. REGLAS DE COSTOS IA (RCOST)

## RCOST-001

Toda interacción IA deberá optimizar consumo de tokens.

## RCOST-002

Se deberá monitorear costo por agente y por funcionalidad.

## RCOST-003

Se priorizarán estrategias de reutilización de contexto.

---

# 21. REGLAS DE RESILIENCIA (RFAIL)

## RFAIL-001

Todo servicio deberá manejar fallos de forma controlada.

## RFAIL-002

Los errores deberán degradar funcionalidad y no colapsar el sistema completo.

## RFAIL-003

Las integraciones externas deberán contemplar timeouts y reintentos controlados.

---

# 22. REGLAS DE PRIVACIDAD Y DATOS (RPRIV)

## RPRIV-001

Los datos de los estudiantes deberán protegerse.

## RPRIV-002

Se aplicará el principio de mínimo privilegio.

## RPRIV-003

Toda consulta deberá respetar restricciones de acceso.

---

# 23. REGLAS PEDAGÓGICAS (RPED)

## RPED-001

Diagnosticar antes de enseñar.

## RPED-002

Adaptar antes de explicar.

## RPED-003

Practicar antes de avanzar.

## RPED-004

Evaluar antes de concluir.

## RPED-005

Priorizar comprensión sobre memorización.

---

# 24. REGLAS DE INTEGRACIÓN (RINT)

## RINT-001

Toda integración deberá definirse mediante contratos claros.

## RINT-002

Toda API deberá versionarse.

## RINT-003

Las dependencias externas deberán estar documentadas.

---

# 25. REGLAS DEL AGENT MASTER (RAM)

## RAM-001

El Agent Master tiene autoridad para rechazar decisiones técnicas.

## RAM-002

Toda decisión deberá evaluarse desde:

* Arquitectura.
* Seguridad.
* Rendimiento.
* Escalabilidad.
* UX.
* Operación.
* Costos.
* Mantenibilidad.

## RAM-003

Si una decisión compromete la visión de OLI, deberá ser rechazada.

---

# 26. REGLAS DE GESTIÓN DEL CAMBIO Y CONTINUIDAD (RCHANGE)

## RCHANGE-001

Todo cambio significativo deberá dejar evidencia trazable.

Un cambio no se considera finalizado únicamente porque el código funcione.

También deberá existir trazabilidad documental y operativa.

---

## RCHANGE-002

Todo cambio que afecte:

* Arquitectura
* Dominio
* Backend
* Frontend
* Base de Datos
* MCPs
* Skills
* Context Engine
* Quality Layer
* Infraestructura

deberá actualizar obligatoriamente:

```text
07_PROJECT_STATE.md
```

---

## RCHANGE-003

La actualización del estado deberá incluir:

* Último cambio realizado.
* Fecha.
* Fase actual.
* Subfase actual.
* Próximo paso recomendado.
* Riesgos identificados.
* Decisiones pendientes.

---

## RCHANGE-004

Todo cambio deberá ser versionado mediante Git.

No se permiten cambios permanentes fuera de control de versiones.

---

## RCHANGE-005

Se prohíben commits genéricos.

Ejemplos prohibidos:

```text
update
fix
changes
ajustes
prueba
test
```

---

## RCHANGE-006

Todo commit deberá seguir el formato:

```text
[AREA] Acción realizada
```

Ejemplos:

```text
[ARCH] Definida arquitectura modular backend

[DB] Diseñado modelo inicial de usuarios

[AI] Añadida Skill oli-database

[CTX] Actualizado Context Orchestrator

[QA] Implementados Quality Gates

[DOC] Actualizado Project State
```

---

## RCHANGE-007

Toda decisión arquitectónica relevante deberá registrarse mediante ADR.

No se permitirá modificar decisiones estructurales sin documentación de la decisión.

---

## RCHANGE-008

Toda tarea completada deberá cumplir:

□ Código actualizado

□ Documentación actualizada

□ Project State actualizado

□ Commit generado

□ Quality Gates superados

---

## RCHANGE-009

OpenCode deberá verificar antes de cerrar cualquier tarea:

1. ¿El cambio fue documentado?
2. ¿El estado fue actualizado?
3. ¿Existe trazabilidad?
4. ¿Existe commit descriptivo?
5. ¿La documentación sigue siendo coherente?

---

## RCHANGE-010

La continuidad del proyecto tiene prioridad sobre la velocidad de desarrollo.

Toda implementación deberá permitir que cualquier desarrollador, agente o sesión futura pueda comprender:

* Qué se hizo.
* Por qué se hizo.
* Cuándo se hizo.
* Qué sigue después.

---

## RCHANGE-011

Ninguna funcionalidad se considerará terminada hasta que:

* La implementación exista.
* La documentación esté actualizada.
* El estado del proyecto esté actualizado.
* La trazabilidad permanezca intacta.
* Exista evidencia de versionado.

---

## RCHANGE-012

Ninguna tarea podrá considerarse finalizada hasta cumplir simultáneamente:

1. Actualizar PROJECT_STATE.
2. Superar todos los Quality Gates aplicables.
3. Generar commit descriptivo siguiendo la convención oficial.

Si alguno de estos tres elementos falta, la tarea permanecerá en estado INCOMPLETA.

Esta regla aplica a:

- Código
- Arquitectura
- Base de datos
- Frontend
- Backend
- Skills
- MCPs
- Documentación
- Infraestructura

# 27. DECLARACIÓN FINAL

Estas reglas constituyen la base técnica oficial de OpenCode Learning Intelligence.

Toda propuesta, diseño, implementación o evolución del sistema deberá respetar las disposiciones aquí definidas.

Ninguna excepción podrá aprobarse sin evaluación explícita del Agent Master y sin una justificación técnica documentada.