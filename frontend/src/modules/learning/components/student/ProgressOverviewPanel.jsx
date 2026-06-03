import React from 'react';
import Card from './atoms/Card';
import CompetenceCard from './CompetenceCard';

/**
 * ProgressOverviewPanel — Grid de competencias de una ruta
 * 
 * Muestra todas las competencias de una ruta con sus estados y progreso
 */
export default function ProgressOverviewPanel({ 
  competences = [],
  title = 'Competencias por Ruta'
}) {
  if (!competences.length) {
    return (
      <Card variant="subtle">
        <div className="text-center py-8">
          <p className="text-gray-600">No hay competencias disponibles</p>
        </div>
      </Card>
    );
  }

  return (
    <Card className="w-full">
      <h2 className="text-xl font-bold text-gray-900 mb-6">{title}</h2>
      
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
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
    </Card>
  );
}
