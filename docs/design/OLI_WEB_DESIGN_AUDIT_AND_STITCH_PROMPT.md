# OLI Web Design Audit and Stitch Prompt

## Estado general del proyecto

OLI se encuentra en fase Pre-MVP con una base tecnica funcional: backend FastAPI modular, persistencia PostgreSQL via SQLAlchemy/Alembic, dominio Identity operativo y dominio Learning inicial con competencias, rutas, progreso y evidencias minimas.

El frontend ya consume endpoints reales de Identity y Learning, pero todavia no presenta una experiencia unificada de estudiante. La interfaz actual funciona como panel operativo por slices, no como dashboard educativo principal.

## Preguntas obligatorias de arquitectura

1. Dominios involucrados: Identity, Learning, Assessment, Agent, Knowledge y Analytics. La implementacion inmediata solo debe conectar Identity y Learning porque son los dominios con backend disponible.
2. Bounded contexts representados: Identity para usuario/sesion, Learning para rutas/competencias/progreso, Agent como representacion visual inicial, Assessment y Analytics como areas futuras no persistidas aun.
3. ADRs a respetar: ADR-001 Docker local, ADR-002 Alembic como fuente ejecutable, ADR-003 evidencias de progreso, ADR-004 blueprint oficial, ADR-005 integracion frontend Learning Progress.
4. Alternativa mas simple: crear un dashboard estudiante en React usando endpoints existentes y datos derivados, sin nuevas tablas, endpoints ni motor de diseno complejo.
5. Acoplamiento: bajo si React consume servicios por modulo y no replica reglas de transicion del dominio.
6. Flujo pedagogico: debe mantener diagnostico -> ruta -> practica -> evidencia -> progreso -> recomendacion.
7. Navegacion: debe hacer visibles agentes, rutas, progreso y siguiente paso sin convertir la app en un chatbot ni LMS tradicional.

## Hallazgos por area

### Arquitectura general

El proyecto respeta el Monolito Modular Evolutivo y la separacion por modulos. Backend sigue una estructura cercana a Clean Architecture con domain, application, infrastructure y presentation.

### Dominio

El modelo Learning implementa competencias, rutas y progreso con reglas de transicion en entidad de dominio. Falta implementar Assessment, Agent, Knowledge y Analytics como dominios funcionales reales.

### Backend

Los endpoints existentes son suficientes para un dashboard inicial:

```text
GET /api/v1/identity/users
GET /api/v1/learning/competences
GET /api/v1/learning/users/{user_id}/paths
GET /api/v1/learning/paths/{path_id}/progress
PATCH /api/v1/learning/progress/{progress_id}
```

### Frontend

El frontend esta modularizado por Identity y Learning, pero `App.jsx` renderiza paneles consecutivos sin navegacion global ni experiencia de estudiante. Se requiere una pantalla `PNL_DASHBOARD_STUDENT`.

### Infraestructura

Docker Compose local esta definido para Postgres, backend y frontend. La configuracion es suficiente para Pre-MVP.

### Base de datos

Las tablas respetan convenciones `LIN_`, `HIS_`, `REF_` y `AUD_`. La evidencia Learning esta separada en historico, coherente con ADR-003.

## Riesgos

* Confundir evidencia manual con evaluacion formal de Assessment.
* Crear UI con datos simulados que aparente capacidades no implementadas.
* Duplicar reglas de transicion en React.
* Diseñar un chatbot generico en vez de un ecosistema educativo.
* Mantener endpoints sensibles sin autorizacion real.

## Recomendaciones priorizadas

1. Crear `PNL_DASHBOARD_STUDENT` como dashboard principal conectado a datos reales disponibles.
2. Mantener Agent, Assessment y Analytics como visualizaciones preparatorias claramente no persistidas aun.
3. Preservar servicios frontend por modulo.
4. Usar una paleta clara suave para reducir fatiga visual.
5. Mantener `PNL_LEARNING_PROGRESS` como flujo operativo complementario.

## Quality Gates aplicables

* Gate 0: Comprension.
* Gate 1: Alineacion con producto.
* Gate 2: Dominio.
* Gate 3: Arquitectura.
* Gate 4: Simplicidad.
* Gate 6: Calidad de implementacion.
* Gate 7: Drift control.
* Gate 9: Testing.
* Gate 11: Documentacion.
* Gate 12: Trazabilidad.

## Prompt para Stitch

Crea una interfaz web completa para OpenCode Learning Intelligence (OLI), una plataforma educativa adaptativa basada en agentes de inteligencia artificial para estudiantes universitarios de Ingenieria y Tecnologia.

La interfaz no debe parecer un chatbot generico ni un LMS tradicional. Debe sentirse como un ecosistema inteligente de aprendizaje donde el estudiante puede diagnosticar su nivel, elegir agentes especializados, seguir rutas personalizadas, practicar, recibir retroalimentacion y visualizar su progreso.

Disena una experiencia principal tipo dashboard educativo modular para la pantalla `PNL_DASHBOARD_STUDENT`.

Incluye estas areas:

* Sidebar de navegacion clara con: Inicio, Agentes, Rutas, Progreso, Ejercicios, Evaluacion, Conocimiento.
* Header con estudiante activo, estado del backend, proximo paso recomendado y acceso rapido.
* Panel principal de ruta de aprendizaje activa.
* Seccion de agentes especializados: Programacion, Ciberseguridad y Cloud Computing.
* Tarjetas de progreso por competencia con estados: no iniciado, en progreso, en refuerzo, dominado.
* Panel de diagnostico inicial o nivel actual.
* Lista de ejercicios recomendados.
* Area de feedback pedagogico y recomendacion siguiente.
* Indicadores de avance: competencias dominadas, competencias en refuerzo, ejercicios completados y evidencias registradas.
* Espacio para interaccion con agente, pero sin que toda la interfaz sea solo chat.

Estilo visual:

* Profesional, moderno y elegante.
* Enfocado en aprendizaje prolongado sin fatiga visual.
* Fondo claro o semi-claro con profundidad sutil.
* Paleta suave con azul profundo, slate, lavanda grisaceo, verde menta suave y acentos cyan controlados.
* Evitar contrastes agresivos, colores neon y modo oscuro pesado.
* Usar tarjetas limpias, bordes suaves, sombras sutiles y jerarquia visual clara.
* Tipografia legible y moderna.
* Diseno responsive para desktop y mobile.

Principios UX:

* El estudiante debe entender en menos de 10 segundos donde esta, que esta aprendiendo, que agente puede usar, cual es su proximo paso y como va su progreso.
* Reducir carga cognitiva.
* Priorizar aprendizaje sobre decoracion.
* Mostrar feedback visual constante.
* Facilitar exploracion sin perder orientacion.

Arquitectura frontend esperada:

* Compatible con React + Vite + TailwindCSS.
* Pensada para componentes modulares.
* Separar layout, navegacion, tarjetas, paneles, servicios de datos, componentes de progreso y componentes de agentes.
* No incluir logica de negocio compleja en la UI.
* Los datos deben poder venir de una API FastAPI.

Datos disponibles reales para conectar:

* Usuarios desde `GET /api/v1/identity/users`.
* Competencias desde `GET /api/v1/learning/competences`.
* Rutas desde `GET /api/v1/learning/users/{user_id}/paths`.
* Progreso desde `GET /api/v1/learning/paths/{path_id}/progress`.

Datos visuales preparatorios no persistidos aun:

* Agentes disponibles.
* Ejercicios recomendados.
* Feedback pedagogico.
* Diagnostico inicial.

Genera un diseno visual completo, funcional, organizado y listo para convertirse a codigo React modular.

## Plan de implementacion React

1. Crear `frontend/src/modules/learning/pages/StudentDashboard.jsx` como `PNL_DASHBOARD_STUDENT`.
2. Crear componentes modulares: layout, sidebar, hero, metricas, agentes, ruta activa, progreso, ejercicios y feedback.
3. Reutilizar `identityApi.js` y `learningApi.js`.
4. Consumir endpoints reales disponibles y derivar metricas en frontend sin alterar reglas de dominio.
5. Mantener `PNL_LEARNING_PROGRESS` como panel operativo secundario.
6. Validar con `npm run build`.
7. Actualizar `PROJECT_STATE` y `CHANGELOG`.
