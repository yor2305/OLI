import React from 'react';

/**
 * Card — Contenedor base reutilizable para secciones
 * 
 * @param {ReactNode} children - Contenido de la tarjeta
 * @param {string} className - Clases adicionales
 * @param {string} variant - Estilo de tarjeta (default | elevated | subtle)
 * @param {boolean} interactive - Si es interactiva (hover effect)
 */
export default function Card({ 
  children, 
  className = '', 
  variant = 'default',
  interactive = false 
}) {
  const variantStyles = {
    default: 'bg-white border border-gray-200 shadow-sm',
    elevated: 'bg-white shadow-md border border-gray-100',
    subtle: 'bg-gray-50 border border-gray-100 shadow-xs',
  };

  const hoverStyles = interactive ? 'hover:shadow-md hover:border-blue-300 cursor-pointer transition-all duration-200' : '';

  return (
    <div
      className={`rounded-lg p-6 ${variantStyles[variant]} ${hoverStyles} ${className}`}
      role="article"
    >
      {children}
    </div>
  );
}
