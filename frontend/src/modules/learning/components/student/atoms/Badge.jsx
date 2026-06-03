import React from 'react';

/**
 * Badge — Etiqueta de estado para competencias y elementos pedagógicos
 * 
 * Variantes de color:
 * - success: Verde (dominado)
 * - warning: Ámbar (refuerzo)
 * - info: Azul (en progreso)
 * - neutral: Gris (no iniciado)
 */
export default function Badge({ 
  label, 
  variant = 'neutral',
  size = 'md' 
}) {
  const variants = {
    success: 'bg-green-50 text-green-700 border border-green-200',
    warning: 'bg-amber-50 text-amber-700 border border-amber-200',
    info: 'bg-blue-50 text-blue-700 border border-blue-200',
    neutral: 'bg-gray-100 text-gray-700 border border-gray-300',
  };

  const sizes = {
    sm: 'px-2 py-1 text-xs font-medium',
    md: 'px-3 py-1.5 text-sm font-semibold',
    lg: 'px-4 py-2 text-base font-semibold',
  };

  return (
    <span 
      className={`inline-flex items-center rounded-full whitespace-nowrap ${variants[variant]} ${sizes[size]}`}
      role="status"
      aria-label={`Estado: ${label}`}
    >
      {label}
    </span>
  );
}
