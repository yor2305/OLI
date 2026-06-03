import React from 'react';

/**
 * ProgressBar — Barra de progreso lineal para competencias
 * 
 * @param {number} value - Porcentaje actual (0-100)
 * @param {string} variant - Coloración (success | info | warning | neutral)
 * @param {boolean} showLabel - Mostrar porcentaje
 */
export default function ProgressBar({ 
  value = 0, 
  variant = 'info',
  showLabel = true,
  size = 'md'
}) {
  const variantColors = {
    success: 'bg-green-600',
    info: 'bg-blue-600',
    warning: 'bg-amber-600',
    neutral: 'bg-gray-400',
  };

  const sizes = {
    sm: 'h-1.5',
    md: 'h-2.5',
    lg: 'h-3.5',
  };

  const clampedValue = Math.min(Math.max(value, 0), 100);

  return (
    <div className="flex items-center gap-3">
      <div className={`flex-1 bg-gray-200 rounded-full overflow-hidden ${sizes[size]}`}>
        <div
          className={`${variantColors[variant]} h-full rounded-full transition-all duration-500 ease-out`}
          style={{ width: `${clampedValue}%` }}
          role="progressbar"
          aria-valuenow={clampedValue}
          aria-valuemin={0}
          aria-valuemax={100}
        />
      </div>
      {showLabel && (
        <span className="text-sm font-semibold text-gray-700 min-w-[45px] text-right">
          {Math.round(clampedValue)}%
        </span>
      )}
    </div>
  );
}
