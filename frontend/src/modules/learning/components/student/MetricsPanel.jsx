import React from 'react';
import Card from './atoms/Card';

/**
 * MetricsPanel — Panel de 4 KPIs principales
 * 
 * Muestra:
 * - Competencias dominadas (verde)
 * - En progreso (azul)
 * - Refuerzo necesario (ámbar)
 * - Evidencias recolectadas (azul)
 */
export default function MetricsPanel({ 
  mastered = 5,
  inProgress = 2,
  reinforcement = 1,
  evidences = 12
}) {
  const metrics = [
    {
      label: 'Dominadas',
      value: mastered,
      icon: '✓',
      color: 'bg-green-50 text-green-700 border-green-200',
    },
    {
      label: 'En Progreso',
      value: inProgress,
      icon: '⏳',
      color: 'bg-blue-50 text-blue-700 border-blue-200',
    },
    {
      label: 'Refuerzo',
      value: reinforcement,
      icon: '⚠',
      color: 'bg-amber-50 text-amber-700 border-amber-200',
    },
    {
      label: 'Evidencias',
      value: evidences,
      icon: '📋',
      color: 'bg-blue-50 text-blue-700 border-blue-200',
    },
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {metrics.map((metric, idx) => (
        <Card key={idx} variant="default">
          <div className="flex items-start gap-4">
            <div className={`text-2xl p-3 rounded-lg ${metric.color} border`}>
              {metric.icon}
            </div>
            <div>
              <p className="text-gray-600 text-sm font-medium">{metric.label}</p>
              <p className="text-3xl font-bold text-gray-900 mt-1">{metric.value}</p>
            </div>
          </div>
        </Card>
      ))}
    </div>
  );
}
