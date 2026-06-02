export default function StudentHero({ activePath, selectedUser, users, onUserChange }) {
  return (
    <header className="student-hero" id="inicio">
      <div>
        <p className="eyebrow">PNL_DASHBOARD_STUDENT</p>
        <h1>Aprende con rutas, agentes y progreso visible.</h1>
        <p className="lead">
          OLI organiza tu aprendizaje por competencias: diagnostica, aprende, practica, evidencia y
          avanza con acompanamiento guiado.
        </p>
      </div>
      <div className="student-context-card">
        <label>
          Estudiante activo
          <select value={selectedUser?.id ?? ''} onChange={(event) => onUserChange(event.target.value)}>
            <option value="" disabled>
              Selecciona estudiante
            </option>
            {users.map((user) => (
              <option key={user.id} value={user.id}>
                {user.full_name}
              </option>
            ))}
          </select>
        </label>
        <div>
          <span>Ruta activa</span>
          <strong>{activePath?.title ?? 'Sin ruta activa'}</strong>
        </div>
      </div>
    </header>
  )
}
