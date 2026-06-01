# 05_DOMAIN_MODEL.md

# OpenCode Learning Intelligence (OLI)

## Modelo de Dominio

**Versión:** 1.0

**Estado:** Oficial

**Clasificación:** Modelo Conceptual del Sistema

---

# 1. PROPÓSITO

Este documento define el modelo de dominio oficial de OpenCode Learning Intelligence (OLI).

Su objetivo es describir las principales áreas funcionales, entidades, relaciones y conceptos de negocio que representan el corazón del sistema.

El modelo de dominio no debe confundirse con el modelo de base de datos.
Primero se modela el negocio. Después se diseñan las tablas.

---

# 2. PRINCIPIO CENTRAL DEL DOMINIO

OLI no gira alrededor de cursos tradicionales.

OLI gira alrededor de:

* Competencias.
* Diagnósticos.
* Perfiles de aprendizaje.
* Rutas adaptativas.
* Ejercicios.
* Evaluaciones.
* Progreso.
* Agentes especializados.
* Conocimiento contextualizado.

La unidad central del sistema no es el contenido, sino el aprendizaje del estudiante.

---

# 3. DOMINIOS PRINCIPALES

OLI se organizará inicialmente en seis dominios principales:

```text
Identity Domain
Learning Domain
Assessment Domain
Agent Domain
Knowledge Domain
Analytics Domain
```

Cada dominio tendrá responsabilidades claramente separadas para evitar acoplamiento innecesario.

---

# 4. IDENTITY DOMAIN

## Propósito

Gestionar usuarios, roles, permisos y sesiones del sistema.

## Entidades principales

### Usuario

Representa a una persona que interactúa con OLI.

Puede ser:

* Estudiante.
* Profesor.
* Administrador.

Atributos conceptuales:

* Identificador.
* Nombre.
* Correo.
* Rol.
* Estado.
* Fecha de registro.

---

### Rol

Define el tipo de acceso del usuario.

Roles iniciales:

* Estudiante.
* Profesor.
* Administrador.

---

### Permiso

Representa una acción permitida dentro del sistema.

Ejemplos:

* Acceder a agentes.
* Consultar progreso.
* Administrar usuarios.
* Ver analítica.

---

### Sesion

Representa una sesión activa o histórica de usuario.

Permite trazabilidad y control de acceso.

---

# 5. LEARNING DOMAIN

## Propósito

Gestionar el proceso de aprendizaje adaptativo del estudiante.

Este es el dominio principal de OLI.

## Entidades principales

### PerfilAprendizaje

Representa la forma en que el estudiante aprende y su estado académico actual.

Atributos conceptuales:

* Nivel actual.
* Fortalezas.
* Debilidades.
* Ritmo de aprendizaje.
* Preferencias de explicación.
* Historial de desempeño.

---

### Competencia

Representa una habilidad concreta que el estudiante debe desarrollar.

Ejemplos:

* Comprender variables.
* Resolver algoritmos básicos.
* Aplicar condicionales.
* Identificar SQL Injection.
* Crear un contenedor Docker.

La competencia es una unidad medible de aprendizaje.

---

### ObjetivoAprendizaje

Describe una meta específica asociada a una competencia.

Ejemplo:

> El estudiante será capaz de resolver problemas básicos utilizando estructuras condicionales.

---

### Diagnostico

Representa el proceso mediante el cual OLI identifica el nivel del estudiante.

Debe detectar:

* Conocimientos previos.
* Vacíos conceptuales.
* Nivel de dificultad recomendado.
* Siguiente paso sugerido.

---

### RutaAprendizaje

Representa una secuencia personalizada de competencias, ejercicios y evaluaciones.

No es una ruta fija.

Debe adaptarse al desempeño del estudiante.

---

### Leccion

Representa una unidad explicativa dentro de una ruta.

Puede estar asociada a:

* Texto.
* Ejemplo.
* Analogía.
* Ejercicio guiado.
* Recurso externo.

---

### ProgresoAprendizaje

Representa el avance del estudiante dentro de una ruta o competencia.

Estados posibles:

* No iniciado.
* En progreso.
* En refuerzo.
* Dominado.
* Requiere acompañamiento.

---

# 6. ASSESSMENT DOMAIN

## Propósito

Gestionar ejercicios, evaluaciones, resultados y retroalimentación.

## Entidades principales

### Ejercicio

Representa una actividad práctica generada para el estudiante.

Tipos:

* Conceptual.
* Práctico.
* Código.
* Caso de estudio.
* Reto.
* Simulación de parcial.

---

### Evaluacion

Representa el proceso de revisión de una respuesta del estudiante.

Debe evaluar:

* Claridad.
* Exactitud.
* Lógica.
* Comprensión.
* Nivel de dominio.

---

### RespuestaEstudiante

Representa la respuesta dada por el estudiante a un ejercicio.

Puede contener:

* Texto.
* Código.
* Selección.
* Explicación paso a paso.

---

### ResultadoEvaluacion

Representa el resultado de una evaluación.

Debe indicar:

* Puntaje.
* Nivel de dominio.
* Errores detectados.
* Recomendación.
* Competencias afectadas.

---

### Retroalimentacion

Representa la explicación que recibe el estudiante después de ser evaluado.

Debe ser:

* Clara.
* Constructiva.
* Adaptada al nivel.
* Orientada a mejora.

---

# 7. AGENT DOMAIN

## Propósito

Gestionar los agentes especializados de OLI.

Los agentes no son sistemas independientes.
Son especializaciones del Core Learning Engine.

## Entidades principales

### Agente

Representa un agente especializado.

Agentes iniciales:

* Agente Programación.
* Agente Ciberseguridad.
* Agente Cloud.

---

### EspecializacionAgente

Define el dominio de conocimiento de un agente.

Ejemplos:

* Programación.
* Ciberseguridad.
* Cloud Computing.

---

### ConfiguracionAgente

Representa las reglas, prompts, MCPs y capacidades asociadas a un agente.

Debe incluir:

* Propósito.
* Límites.
* MCPs asociados.
* Modo pedagógico.
* Reglas de respuesta.
* Nivel de profundidad.

---

### InteraccionAgente

Representa una interacción entre usuario y agente.

Puede formar parte de una conversación o de un flujo de aprendizaje.

---

### Conversacion

Representa un hilo de interacción entre usuario y agente.

---

### Mensaje

Representa una unidad de comunicación dentro de una conversación.

Puede ser generado por:

* Usuario.
* Agente.
* Sistema.

---

# 8. KNOWLEDGE DOMAIN

## Propósito

Gestionar fuentes de conocimiento, MCPs, contexto y documentación especializada.

## Entidades principales

### MCP

Representa una herramienta o fuente externa que amplía las capacidades de un agente.

Ejemplos:

* MCP Python.
* MCP OWASP.
* MCP Docker.
* MCP AWS.
* MCP Context7.

---

### FuenteConocimiento

Representa una fuente confiable de información.

Ejemplos:

* Documentación oficial.
* Repositorios técnicos.
* Manuales.
* Guías.
* Estándares.
* Recursos institucionales.

---

### ContextoConocimiento

Representa el contexto utilizado por un agente para responder o enseñar.

Debe ser:

* Relevante.
* Actualizado.
* Específico.
* Controlado.

---

### DocumentoConocimiento

Representa un documento técnico o académico usado para alimentar el sistema.

---

# 9. ANALYTICS DOMAIN

## Propósito

Gestionar métricas, indicadores y analítica de aprendizaje.

## Entidades principales

### MetricaAprendizaje

Representa una medición del proceso de aprendizaje.

Ejemplos:

* Tiempo de estudio.
* Ejercicios completados.
* Competencias dominadas.
* Nivel de dificultad alcanzado.

---

### IndicadorProgreso

Representa un indicador agregado del avance del estudiante.

---

### RiesgoAprendizaje

Representa una señal de posible dificultad o estancamiento.

Ejemplos:

* Repetición de errores.
* Bajo desempeño.
* Abandono de ruta.
* Dificultad persistente en una competencia.

---

### RecomendacionAprendizaje

Representa una sugerencia generada por el sistema para mejorar el aprendizaje.

Ejemplos:

* Reforzar variables.
* Repetir ejercicios de ciclos.
* Practicar SQL Injection básico.
* Revisar fundamentos de Docker.

---

# 10. RELACIONES PRINCIPALES

## Usuario y PerfilAprendizaje

Un usuario estudiante posee un perfil de aprendizaje.

```text
Usuario → PerfilAprendizaje
```

---

## PerfilAprendizaje y Competencias

Un perfil registra el estado del estudiante frente a múltiples competencias.

```text
PerfilAprendizaje → Competencias
```

---

## Competencia y RutaAprendizaje

Una ruta está compuesta por competencias organizadas progresivamente.

```text
RutaAprendizaje → Competencias
```

---

## RutaAprendizaje y Ejercicios

Una ruta contiene ejercicios asociados a competencias específicas.

```text
RutaAprendizaje → Ejercicios
```

---

## Ejercicio y Evaluacion

Cada ejercicio puede ser evaluado.

```text
Ejercicio → Evaluacion
```

---

## Evaluacion y Retroalimentacion

Toda evaluación debe producir retroalimentación.

```text
Evaluacion → Retroalimentacion
```

---

## Agente y MCP

Un agente puede utilizar múltiples MCPs.

```text
Agente → MCPs
```

---

## Agente y Conversacion

Un agente puede participar en múltiples conversaciones.

```text
Agente → Conversaciones
```

---

## Usuario y ProgresoAprendizaje

El progreso pertenece a un usuario y a una ruta o competencia.

```text
Usuario → ProgresoAprendizaje
```

---

# 11. FLUJO CONCEPTUAL PRINCIPAL

El flujo principal de aprendizaje en OLI será:

```text
Usuario
↓
Selecciona Agente
↓
Diagnóstico
↓
PerfilAprendizaje
↓
RutaAprendizaje
↓
Explicación Adaptativa
↓
Ejercicio
↓
RespuestaEstudiante
↓
Evaluacion
↓
Retroalimentacion
↓
Actualización de Progreso
↓
Nueva Recomendación
```

Este flujo representa el núcleo funcional del sistema.

---

# 12. REGLAS DEL DOMINIO

## DR-01

Todo proceso de aprendizaje debe iniciar con diagnóstico o información previa suficiente.

---

## DR-02

Ningún agente debe enseñar sin considerar el nivel del estudiante.

---

## DR-03

Toda competencia debe poder evaluarse.

---

## DR-04

Toda evaluación debe producir retroalimentación.

---

## DR-05

Toda ruta de aprendizaje debe poder adaptarse.

---

## DR-06

El progreso debe reflejar evidencia real de aprendizaje.

---

## DR-07

Los agentes no deben duplicar la lógica del Core Learning Engine.

---

## DR-08

Los MCPs deben aportar conocimiento especializado al agente.

---

# 13. MODELO DE COMPETENCIAS

Las competencias serán el eje del aprendizaje.

Cada competencia deberá tener:

* Nombre.
* Descripción.
* Nivel.
* Dominio.
* Prerrequisitos.
* Criterios de evaluación.
* Ejercicios asociados.
* Estado de progreso.

Ejemplo:

```text
Competencia:
Comprender estructuras condicionales

Dominio:
Programación

Prerrequisitos:
Variables
Operadores lógicos

Criterio:
El estudiante resuelve problemas básicos usando if/else.
```

---

# 14. MODELO DE PROGRESO

El progreso no debe basarse únicamente en haber visto contenido.

Debe basarse en evidencia.

Estados sugeridos:

* No iniciado.
* Visto.
* Practicado.
* Evaluado.
* Dominado.
* En refuerzo.

Un tema no se considera dominado solo por haber sido explicado.

---

# 15. MODELO DE AGENTES

Los agentes se diseñan como especializaciones del aprendizaje.

Todos comparten:

* Diagnóstico.
* Explicación adaptativa.
* Ejercicios.
* Evaluación.
* Progreso.
* Ruta de aprendizaje.

Difieren en:

* Dominio de conocimiento.
* MCPs.
* Ejemplos.
* Profundidad técnica.
* Tipo de ejercicios.

---

# 16. MODELO DE CONOCIMIENTO

El conocimiento deberá ser modular.

Cada fuente o MCP deberá estar asociado a:

* Dominio.
* Agente.
* Versión.
* Propósito.
* Nivel de confianza.
* Fecha de actualización.

---

# 17. MODELO ANALÍTICO

La analítica deberá responder preguntas como:

* ¿Qué competencias domina el estudiante?
* ¿En qué temas se atasca?
* ¿Qué agente utiliza más?
* ¿Qué ruta tiene mayor abandono?
* ¿Qué ejercicios generan mayor dificultad?
* ¿Qué recomendaciones son más efectivas?

---

# 18. LÍMITES DEL MODELO DE DOMINIO

Este documento no define:

* Tablas físicas.
* Campos exactos de base de datos.
* Endpoints.
* Componentes React.
* Migraciones.
* Implementación técnica.

Esos elementos deberán derivarse posteriormente del modelo de dominio.

---

# 19. DECLARACIÓN FINAL

El dominio de OpenCode Learning Intelligence se centra en el aprendizaje adaptativo basado en competencias.

OLI no debe diseñarse como una simple plataforma de cursos ni como un chatbot con agentes.

Debe diseñarse como un ecosistema donde estudiantes, agentes, competencias, rutas, evaluaciones, conocimiento especializado y progreso trabajan de forma coordinada para desarrollar habilidades reales en Ingeniería y Tecnología.
