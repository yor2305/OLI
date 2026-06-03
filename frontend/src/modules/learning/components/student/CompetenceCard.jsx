import React from 'react';
import Card from './atoms/Card';
import Badge from './atoms/Badge';
import ProgressBar from './atoms/ProgressBar';

/**
 * CompetenceCard — Tarjeta individual de competencia
 * 
 * Muestra:
 * - Nombre de competencia
 * - Estado (completado, en progreso, refuerzo, no iniciado)
 * - Barra de progreso
 * - Nivel de dificultad
 * - Número de evidencias
 */
export default function CompetenceCard({ 
  name,
  status = 'not_started', // not_started | in_progress | reinforcement | mastered
  progress = 0,
  level = 'BASIC',
  evidenceCount = 0
}) {
  const statusConfig = {
    mastered: {
      badge: 'Dominado',
      variant: 'success',
      color: 'green',
    },
    in_progress: {
      badge: 'En Progreso',
      variant: 'info',
      color: 'blue',
    },
    reinforcement: {
      badge: 'Refuerzo',
      variant: 'warning',
      color: 'amber',
    },
    not_started: {
      badge: 'No Iniciado',
      variant: 'neutral',
      color: 'gray',
    },
  };

  const config = statusConfig[status];

  return (
    <Card 
      variant={status === 'mastered' ? 'elevated' : 'default'}
      className={status === 'mastered' ? 'border-green-200' : ''}
    >
      <div className="space-y-3">
        {/* Header */}
        <div className="flex items-start justify-between gap-2">
          <h3 className="font-semibold text-gray-900 flex-1 text-sm md:text-base">
            {name}
          </h3>
          <Badge 
            label={config.badge} 
            variant={config.variant}
            size="sm"
          />
        </div>

        {/* Progress */}
        {status !== 'not_started' && (
          <>
            <ProgressBar 
              value={progress} 
              variant={config.variant === 'neutral' ? 'neutral' : config.variant === 'success' ? 'success' : config.variant}
              showLabel={true}
              size="sm"
            />
          </>
        )}

        {/* Footer */}
        <div className="flex items-center justify-between text-xs text-gray-600 pt-2 border-t border-gray-100">
          <span className="font-medium uppercase">{level}</span>
          <span>{evidenceCount} {evidenceCount === 1 ? 'evidencia' : 'evidencias'}</span>
        </div>
      </div>
    </Card>
  );
}
