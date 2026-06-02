export default function ActivePathPanel({ activePath, paths, selectedPathId, onPathChange }) {
  return (
    <section className="student-panel" id="rutas">
      <div className="panel-heading compact-heading">
        <div>
          <p className="panel-kicker">PNL_LEARNING_ROUTE_ACTIVE</p>
          <h2>Ruta de aprendizaje activa</h2>
        </div>
        <span className="pill">{paths.length} rutas</span>
      </div>
      <label className="soft-field">
        Cambiar ruta
        <select value={selectedPathId} onChange={(event) => onPathChange(event.target.value)}>
          <option value="" disabled>
            Selecciona una ruta
          </option>
          {paths.map((path) => (
            <option key={path.id} value={path.id}>
              {path.title}
            </option>
          ))}
        </select>
      </label>
      <div className="active-path-card">
        <span>{activePath?.status ?? 'SIN_RUTA'}</span>
        <h3>{activePath?.title ?? 'Crea una ruta para iniciar'}</h3>
        <p>{activePath?.objective ?? 'El dashboard se activara cuando exista una ruta asociada al usuario.'}</p>
      </div>
    </section>
  )
}
