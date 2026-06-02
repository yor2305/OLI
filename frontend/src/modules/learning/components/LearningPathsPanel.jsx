export default function LearningPathsPanel({ loading, paths, selectedPathId, onSelectPath }) {
  return (
    <article className="panel-card">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_LEARNING_PATHS</p>
          <h2>Rutas del usuario</h2>
        </div>
        <span className="pill">{loading ? 'Cargando' : `${paths.length} rutas`}</span>
      </div>
      <div className="learning-list">
        {paths.map((path) => (
          <button
            className={`learning-item ${path.id === selectedPathId ? 'selected' : ''}`}
            key={path.id}
            type="button"
            onClick={() => onSelectPath(path.id)}
          >
            <strong>{path.title}</strong>
            <span>{path.status}</span>
            <p>{path.objective}</p>
          </button>
        ))}
        {!paths.length ? <p className="empty-state">No hay rutas para el usuario seleccionado.</p> : null}
      </div>
    </article>
  )
}
