import React from 'react';

/**
 * Card — Contenedor premium glassmorphic
 */
export default function Card({
  children,
  className = '',
  variant = 'default',
  interactive = false,
}) {
  const variantClass = variant === 'elevated' ? 'oli-card oli-card-elevated' : 'oli-card';
  const interactiveClass = interactive ? 'oli-card-interactive' : '';

  return (
    <div className={`${variantClass} ${interactiveClass} ${className}`} role="article">
      {children}
    </div>
  );
}
