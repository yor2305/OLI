import React from 'react';
import CompetenceCard from './CompetenceCard';

/**
 * ProgressOverviewPanel — Grid de competencias con header
 */
export default function ProgressOverviewPanel({
  competences = [],
  title = 'Competencias',
}) {
  return (
    <section>
      <div className="oli-section-header">
        <div>
          <div className="oli-section-eyebrow">Progreso</div>
          <h2 className="oli-section-title">{title}</h2>
          <p className="oli-section-description">
            Sigue el avance de tus competencias y enfoca tu próximo paso.
          </p>
        </div>
      </div>

      {competences.length === 0 ? (
        <div className="oli-card">
          <div className="oli-empty">
            No hay competencias disponibles. Selecciona una ruta para comenzar.
          </div>
        </div>
      ) : (
        <div className="oli-competences-grid">
          {competences.map((comp) => (
            <CompetenceCard
              key={comp.id}
              name={comp.name}
              status={comp.status}
              progress={comp.progress}
              level={comp.level}
              evidenceCount={comp.evidenceCount}
            />
          ))}
        </div>
      )}
    </section>
  );
}
