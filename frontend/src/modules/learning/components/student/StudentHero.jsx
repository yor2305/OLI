import React from 'react';

/**
 * StudentHero — Bienvenida premium con gradient mesh y progreso destacado
 */
export default function StudentHero({
  studentName = 'Estudiante',
  activePath = 'Sin ruta activa',
  progress = 0,
  recommendation = 'Continúa explorando tu ruta de aprendizaje',
  onContinueClick = () => {},
  onViewAllClick = () => {},
}) {
  const clampedProgress = Math.min(Math.max(progress, 0), 100);

  return (
    <section className="oli-hero" aria-labelledby="hero-title">
      <div className="oli-hero-content">
        <div>
          <div className="oli-hero-greeting">Bienvenido de vuelta</div>
          <h1 id="hero-title" className="oli-hero-title">
            ¡Hola, {studentName}!
          </h1>
          <p className="oli-hero-subtitle">{recommendation}</p>

          <div className="oli-hero-meta">
            <span className="oli-hero-pill">
              <span className="oli-hero-pill-dot" />
              Ruta activa: {activePath}
            </span>
            <button
              type="button"
              className="oli-btn oli-btn-primary oli-btn-sm"
              onClick={onContinueClick}
              aria-label="Continuar ruta de aprendizaje"
            >
              Continuar →
            </button>
            <button
              type="button"
              className="oli-btn oli-btn-ghost oli-btn-sm"
              onClick={onViewAllClick}
              aria-label="Ver todas las rutas"
            >
              Ver Todas
            </button>
          </div>
        </div>

        <div className="oli-hero-progress">
          <div className="oli-hero-progress-label">
            <span className="oli-hero-progress-text">Progreso</span>
            <span className="oli-hero-progress-value">{Math.round(clampedProgress)}%</span>
          </div>
          <div className="oli-hero-progress-track">
            <div
              className="oli-hero-progress-fill"
              style={{ width: `${clampedProgress}%` }}
              role="progressbar"
              aria-valuenow={clampedProgress}
              aria-valuemin={0}
              aria-valuemax={100}
            />
          </div>
        </div>
      </div>
    </section>
  );
}
