import React from 'react';

/**
 * ProgressBar — Barra de progreso premium con glow effect
 */
export default function ProgressBar({
  value = 0,
  variant = 'info',
  showLabel = true,
  size = 'md',
}) {
  const clampedValue = Math.min(Math.max(value, 0), 100);

  return (
    <div className="oli-competence-progress">
      <div className="oli-competence-progress-bar">
        <div
          className={`oli-competence-progress-fill oli-competence-progress-fill-${variant}`}
          style={{ width: `${clampedValue}%` }}
          role="progressbar"
          aria-valuenow={clampedValue}
          aria-valuemin={0}
          aria-valuemax={100}
        />
      </div>
      {showLabel && (
        <div style={{ marginTop: '6px', fontSize: '11px', color: 'var(--oli-text-tertiary)', fontWeight: 600 }}>
          {Math.round(clampedValue)}%
        </div>
      )}
    </div>
  );
}
