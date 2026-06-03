import React from 'react';

const PRIORITY_LABELS = {
  HIGH: 'Prioridad Alta',
  MEDIUM: 'Prioridad Media',
  LOW: 'Prioridad Baja',
};

const PRIORITY_VARIANTS = {
  HIGH: 'warning',
  MEDIUM: 'info',
  LOW: 'neutral',
};

/**
 * NextStepPanel — Panel de próxima acción recomendada
 */
export default function NextStepPanel({
  nextAction,
  nextCompetence,
  completionRate = 0,
  recommendation,
}) {
  const priorityLabel = PRIORITY_LABELS[recommendation?.priority] ?? 'Avance de ruta';
  const priorityVariant = PRIORITY_VARIANTS[recommendation?.priority] ?? 'info';

  return (
    <article className="oli-card oli-card-elevated" aria-labelledby="next-step-title">
      <div className="oli-card-header">
        <div>
          <div className="oli-section-eyebrow">Siguiente paso</div>
          <h3 id="next-step-title" className="oli-card-title">
            {nextAction || 'Continúa tu aprendizaje'}
          </h3>
        </div>
        <span className={`oli-badge oli-badge-${priorityVariant}`}>{priorityLabel}</span>
      </div>

      <p style={{ color: 'var(--oli-text-secondary)', fontSize: '14px', lineHeight: 1.6, margin: 0 }}>
        {recommendation?.description ??
          (nextCompetence
            ? nextCompetence.description
            : 'OLI te orienta paso a paso: primero ruta, luego práctica, evidencia y evaluación.')}
      </p>

      {recommendation?.reason && (
        <p style={{ color: 'var(--oli-text-tertiary)', fontSize: '13px', margin: '12px 0 0', fontStyle: 'italic' }}>
          {recommendation.reason}
        </p>
      )}

      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          marginTop: '20px',
          paddingTop: '16px',
          borderTop: '1px solid var(--oli-border-subtle)',
        }}
      >
        <span style={{ fontSize: '11px', color: 'var(--oli-text-tertiary)', textTransform: 'uppercase', letterSpacing: '0.08em', fontWeight: 600 }}>
          Avance global
        </span>
        <span style={{ fontSize: '20px', fontWeight: 800, color: 'var(--oli-text-primary)', letterSpacing: '-0.02em' }}>
          {completionRate}%
        </span>
      </div>
    </article>
  );
}
