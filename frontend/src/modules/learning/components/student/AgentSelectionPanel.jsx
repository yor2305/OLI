const agents = [
  {
    name: 'Agente Programacion',
    domain: 'Algoritmos, logica y Python',
    status: 'Disponible para MVP',
  },
  {
    name: 'Agente Ciberseguridad',
    domain: 'OWASP, SQL Injection y seguridad web',
    status: 'Preparado para integracion',
  },
  {
    name: 'Agente Cloud',
    domain: 'Docker, Kubernetes y AWS',
    status: 'Preparado para integracion',
  },
]

export default function AgentSelectionPanel() {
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
    </section>
  )
}
