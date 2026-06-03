const agents = [
  {
    name: 'Agente Programacion',
    domain: 'Algoritmos, logica y Python',
    status: 'Recomendado para iniciar',
  },
  {
    name: 'Agente Ciberseguridad',
    domain: 'OWASP, SQL Injection y seguridad web',
    status: 'Listo para rutas futuras',
  },
  {
    name: 'Agente Cloud',
    domain: 'Docker, Kubernetes y AWS',
    status: 'Listo para practica guiada',
  },
]

import { memo } from 'react'

// Datos estáticos: el panel nunca cambia con el estado del dashboard.
// memo lo excluye de la cascada de re-renders del hook de datos.
function AgentSelectionPanel() {
  return (
    <section className="student-panel" id="agentes">
      <div className="panel-heading compact-heading">
        <div>
          <p className="panel-kicker">PNL_AGENT_SELECTION</p>
          <h2>Agentes especializados</h2>
        </div>
        <span className="pill">3 dominios MVP</span>
      </div>
      <div className="agent-grid">
        {agents.map((agent) => (
          <article className="agent-card" key={agent.name}>
            <span>{agent.status}</span>
            <h3>{agent.name}</h3>
            <p>{agent.domain}</p>
          </article>
        ))}
      </div>
      <div className="knowledge-strip" id="conocimiento">
        <span>Conocimiento especializado</span>
        <p>Los agentes se apoyaran en fuentes verificadas y MCPs; por ahora la pantalla muestra el ecosistema sin simular respuestas no implementadas.</p>
      </div>
    </section>
  )
}

export default memo(AgentSelectionPanel)
