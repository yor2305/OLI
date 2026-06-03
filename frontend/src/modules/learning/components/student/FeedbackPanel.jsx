import React from 'react';

/**
 * FeedbackPanel — Retroalimentación pedagógica adaptativa
 */
export default function FeedbackPanel({
  masteredCount = 0,
  nextAction = 'Continúa explorando',
  reinforcementCount = 0,
}) {
  return (
    <article className="oli-card" aria-labelledby="feedback-title">
      <div className="oli-card-header">
        <div>
          <div className="oli-section-eyebrow">Feedback</div>
          <h3 id="feedback-title" className="oli-card-title">
            Retroalimentación Pedagógica
          </h3>
        </div>
      </div>

      <p style={{ color: 'var(--oli-text-secondary)', fontSize: '14px', lineHeight: 1.6, margin: 0 }}>
        Mantén el ritmo: domina competencias con evidencia y vuelve a refuerzo cuando detectes dudas.
      </p>

      <p style={{ color: 'var(--oli-text-secondary)', fontSize: '14px', lineHeight: 1.6, margin: '12px 0 0' }}>
        Tu siguiente acción sugerida es:{' '}
        <strong style={{ color: 'var(--oli-text-primary)' }}>{nextAction}</strong>.
      </p>

      <div
        style={{
          display: 'flex',
          gap: '12px',
          marginTop: '20px',
          paddingTop: '16px',
          borderTop: '1px solid var(--oli-border-subtle)',
        }}
      >
        <span className="oli-badge oli-badge-success">
          ✓ {masteredCount} dominadas
        </span>
        <span className="oli-badge oli-badge-warning">
          ↻ {reinforcementCount} en refuerzo
        </span>
      </div>
    </article>
  );
}
