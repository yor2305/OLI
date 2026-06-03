import React from 'react';

const DIAGNOSTIC_LABELS = {
  NO_ROUTE: 'Sin ruta activa',
  READY_TO_START: 'Listo para iniciar',
  ACTIVE: 'Aprendizaje activo',
  NEEDS_REINFORCEMENT: 'Necesita refuerzo',
  MASTERING: 'Ruta dominada',
};

const DIAGNOSTIC_VARIANTS = {
  NO_ROUTE: 'neutral',
  READY_TO_START: 'info',
  ACTIVE: 'info',
  NEEDS_REINFORCEMENT: 'warning',
  MASTERING: 'success',
};

/**
 * DiagnosticPanel — Estado actual de aprendizaje
 */
export default function DiagnosticPanel({
  diagnosticSummary,
  progressItems = [],
  startedCount = 0,
  reinforcementCount = 0,
}) {
  const level = diagnosticSummary?.level;
  const status = level
    ? DIAGNOSTIC_LABELS[level] ?? level
    : progressItems.length === 0
    ? 'Pendiente de ruta'
    : reinforcementCount > 0
    ? 'Necesita refuerzo'
    : startedCount > 0
    ? 'Aprendizaje activo'
    : 'Listo para iniciar';

  const variant = level ? DIAGNOSTIC_VARIANTS[level] ?? 'info' : 'info';

  const description =
    diagnosticSummary?.summary ??
    (progressItems.length === 0
      ? 'Selecciona una ruta para que OLI pueda ordenar tu siguiente práctica.'
      : reinforcementCount > 0
      ? 'Hay competencias que conviene repasar antes de avanzar.'
      : startedCount > 0
      ? 'Ya tienes evidencia de avance. Continúa practicando para dominar la ruta.'
      : 'Empieza con una competencia base y registra evidencia de práctica.');

  return (
    <article className="oli-card" aria-labelledby="diagnostic-title">
      <div className="oli-card-header">
        <div>
          <div className="oli-section-eyebrow">Diagnóstico</div>
          <h3 id="diagnostic-title" className="oli-card-title">
            Estado de Aprendizaje
          </h3>
        </div>
        <span className={`oli-badge oli-badge-${variant}`}>{status}</span>
      </div>

      <p style={{ color: 'var(--oli-text-secondary)', fontSize: '14px', lineHeight: 1.6, margin: 0 }}>
        {description}
      </p>

      {diagnosticSummary?.recommended_action && (
        <div
          style={{
            marginTop: '16px',
            padding: '12px 16px',
            background: 'rgba(99, 102, 241, 0.08)',
            border: '1px solid rgba(99, 102, 241, 0.2)',
            borderRadius: 'var(--oli-radius-md)',
            fontSize: '13px',
            color: 'var(--oli-text-primary)',
          }}
        >
          <strong style={{ color: 'var(--oli-accent-primary)' }}>Acción recomendada:</strong>{' '}
          {diagnosticSummary.recommended_action}
        </div>
      )}
    </article>
  );
}
