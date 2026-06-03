import React from 'react';

/**
 * Badge — Etiqueta de estado premium
 */
export default function Badge({ label, variant = 'neutral', size = 'md' }) {
  return (
    <span
      className={`oli-badge oli-badge-${variant}`}
      role="status"
      aria-label={`Estado: ${label}`}
    >
      {label}
    </span>
  );
}
