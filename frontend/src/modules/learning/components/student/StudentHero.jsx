export default function StudentHero({ activePath, health, loading, nextAction, selectedUser }) {
  return (
    <header className="student-hero" id="inicio">
      <div>
        <p className="eyebrow">PNL_DASHBOARD_STUDENT</p>
        <h1>Aprende con una ruta clara y un siguiente paso simple.</h1>
        <p className="lead">
          OLI organiza tu aprendizaje en diagnostico, practica, evidencia y evaluacion para que
          sepas donde estas, que hacer ahora y como avanzas.
        </p>
        <div className="hero-status-row" aria-label="Estado general de la plataforma">
          <span className={health?.status === 'ok' ? 'status-dot ok' : 'status-dot'}>
            Backend {health?.status ?? 'loading'}
          </span>
          <span className="status-dot learning">{loading ? 'Cargando datos' : 'Datos listos'}</span>
        </div>
      </div>
      <div className="student-context-card">
        <div>
          Estudiante activo
          <strong>{selectedUser?.full_name ?? 'Sesion activa'}</strong>
        </div>
        <div>
          <span>Ruta activa</span>
          <strong>{activePath?.title ?? 'Sin ruta activa'}</strong>
        </div>
        <div>
          <span>Proximo paso</span>
          <strong>{nextAction}</strong>
        </div>
      </div>
    </header>
  )
}
