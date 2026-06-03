import React from 'react';
import Card from './atoms/Card';
import ProgressBar from './atoms/ProgressBar';

/**
 * StudentHero — Sección de bienvenida con ruta activa y recomendación
 * 
 * Muestra:
 * - Saludo personalizado
 * - Ruta activa con progreso
 * - Recomendación de siguiente paso
 */
export default function StudentHero({ 
  studentName = 'Estudiante',
  activePath = 'Python Fundamentals',
  progress = 37.5,
  recommendation = 'Revisa los bucles for antes del ejercicio de mañana',
  onContinueClick = () => {},
  onViewAllClick = () => {}
}) {
  return (
    <Card variant="elevated" className="bg-gradient-to-br from-blue-50 to-white">
      <div className="space-y-6">
        {/* Greeting */}
        <div>
          <h1 className="text-3xl md:text-4xl font-bold text-gray-900">
            ¡Hola, {studentName}!
          </h1>
          <p className="text-gray-600 mt-2">Continúa tu viaje de aprendizaje</p>
        </div>

        {/* Active Path */}
        <div className="space-y-4">
          <div>
            <p className="text-sm font-semibold text-gray-700 mb-2">Ruta Activa</p>
            <h2 className="text-xl font-bold text-blue-900">{activePath}</h2>
          </div>

          {/* Progress */}
          <ProgressBar 
            value={progress} 
            variant="info"
            showLabel={true}
            size="md"
          />
          <p className="text-sm text-gray-600">
            Sigues progresando. Mantén el ritmo.
          </p>
        </div>

        {/* Recommendation */}
        <div className="bg-white border border-blue-200 rounded-lg p-4">
          <p className="text-sm font-semibold text-blue-900 mb-1">
            💡 Sugerencia de Siguiente Paso
          </p>
          <p className="text-gray-700">
            {recommendation}
          </p>
        </div>

        {/* CTA Buttons */}
        <div className="flex gap-3 pt-4">
          <button
            onClick={onContinueClick}
            className="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2.5 px-4 rounded-lg transition-colors duration-200"
            aria-label="Continuar ruta"
          >
            Continuar Ruta
          </button>
          <button
            onClick={onViewAllClick}
            className="flex-1 border border-blue-600 hover:bg-blue-50 text-blue-600 font-semibold py-2.5 px-4 rounded-lg transition-colors duration-200"
            aria-label="Ver todas las rutas"
          >
            Ver Todas
          </button>
        </div>
      </div>
    </Card>
  );
}
