import React, { memo } from 'react';

const AGENTS = [
  {
    id: 'programming',
    name: 'Programación',
    icon: '⌨',
    status: 'Activo',
    tags: ['Python', 'Algoritmos', 'Lógica'],
    color: '#6366f1',
    bg: 'rgba(99, 102, 241, 0.12)',
    border: 'rgba(99, 102, 241, 0.25)',
  },
  {
    id: 'security',
    name: 'Ciberseguridad',
    icon: '⚿',
    status: 'Activo',
    tags: ['OWASP', 'SQL Injection', 'Web Sec'],
    color: '#f59e0b',
    bg: 'rgba(245, 158, 11, 0.12)',
    border: 'rgba(245, 158, 11, 0.25)',
  },
  {
    id: 'cloud',
    name: 'Cloud Computing',
    icon: '☁',
    status: 'Activo',
    tags: ['Docker', 'Kubernetes', 'AWS'],
    color: '#06b6d4',
    bg: 'rgba(6, 182, 212, 0.12)',
    border: 'rgba(6, 182, 212, 0.25)',
  },
];

function AgentSelectionPanel() {
  return (
    <section>
      <div className="oli-section-header">
        <div>
          <div className="oli-section-eyebrow">Especialistas</div>
          <h2 className="oli-section-title">Agentes Disponibles</h2>
          <p className="oli-section-description">
            Selecciona un agente especializado para profundizar tu aprendizaje.
          </p>
        </div>
      </div>

      <div className="oli-three-col">
        {AGENTS.map((agent) => (
          <article
            key={agent.id}
            className="oli-agent-card"
            style={{
              '--agent-color': agent.color,
              '--agent-bg': agent.bg,
              '--agent-border': agent.border,
            }}
            role="button"
            tabIndex={0}
            aria-label={`Explorar agente ${agent.name}`}
          >
            <div className="oli-agent-header">
              <div className="oli-agent-icon">{agent.icon}</div>
              <div>
                <h3 className="oli-agent-name">{agent.name}</h3>
                <div className="oli-agent-status">{agent.status}</div>
              </div>
            </div>

            <div className="oli-agent-tags">
              {agent.tags.map((tag) => (
                <span key={tag} className="oli-agent-tag">
                  {tag}
                </span>
              ))}
            </div>

            <div className="oli-agent-cta">
              <span>Explorar agente</span>
              <span className="oli-agent-cta-arrow">→</span>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}

export default memo(AgentSelectionPanel);
