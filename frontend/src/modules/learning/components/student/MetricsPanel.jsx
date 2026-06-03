import React from 'react';

/**
 * MetricsPanel — Grid de 4 KPIs con diseño premium
 */
export default function MetricsPanel({
  mastered = 0,
  inProgress = 0,
  reinforcement = 0,
  evidences = 0,
}) {
  const metrics = [
    { label: 'Dominadas', value: mastered, icon: '✓', variant: 'success' },
    { label: 'En Progreso', value: inProgress, icon: '◐', variant: 'info' },
    { label: 'Refuerzo', value: reinforcement, icon: '!', variant: 'warning' },
    { label: 'Evidencias', value: evidences, icon: '◆', variant: 'cyan' },
  ];

  return (
    <div className="oli-metrics-grid">
      {metrics.map((metric, idx) => (
        <div key={idx} className="oli-metric">
          <div className={`oli-metric-icon oli-metric-icon-${metric.variant}`}>
            {metric.icon}
          </div>
          <div className="oli-metric-label">{metric.label}</div>
          <div className="oli-metric-value">{metric.value}</div>
        </div>
      ))}
    </div>
  );
}
