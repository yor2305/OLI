import React from 'react';
import Badge from './atoms/Badge';

const STATUS_CONFIG = {
  mastered: { label: 'Dominado', variant: 'success', progressVariant: 'success' },
  in_progress: { label: 'En Progreso', variant: 'info', progressVariant: 'info' },
  reinforcement: { label: 'Refuerzo', variant: 'warning', progressVariant: 'warning' },
  not_started: { label: 'No Iniciado', variant: 'neutral', progressVariant: 'neutral' },
};

/**
 * CompetenceCard — Tarjeta de competencia con progreso visual
 */
export default function CompetenceCard({
  name,
  status = 'not_started',
  progress = 0,
  level = 'BASIC',
  evidenceCount = 0,
}) {
  const config = STATUS_CONFIG[status] || STATUS_CONFIG.not_started;
  const showProgress = status !== 'not_started';

  return (
    <div className="oli-competence">
      <div className="oli-competence-header">
        <h3 className="oli-competence-name">{name}</h3>
        <Badge label={config.label} variant={config.variant} size="sm" />
      </div>

      {showProgress && (
        <div className="oli-competence-progress">
          <div className="oli-competence-progress-bar">
            <div
              className={`oli-competence-progress-fill oli-competence-progress-fill-${config.progressVariant}`}
              style={{ width: `${Math.min(Math.max(progress, 0), 100)}%` }}
              role="progressbar"
              aria-valuenow={progress}
              aria-valuemin={0}
              aria-valuemax={100}
            />
          </div>
        </div>
      )}

      <div className="oli-competence-meta">
        <span className="oli-competence-level">{level}</span>
        <span>
          {evidenceCount} {evidenceCount === 1 ? 'evidencia' : 'evidencias'}
        </span>
      </div>
    </div>
  );
}
