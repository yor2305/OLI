export default function ActiveSessionsPanel({ sessions, sessionOwnerId, onEndSession }) {
  return (
    <article className="panel-card panel-span-2">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_IDENTITY_SESSIONS</p>
          <h2>Sesiones activas</h2>
        </div>
        <span className="pill">{sessions.length} activas</span>
      </div>
      <p className="panel-copy">
        {sessionOwnerId
          ? `Sesiones activas del usuario ${sessionOwnerId}`
          : 'Inicia sesión para consultar sesiones activas del usuario autenticado.'}
      </p>
      <div className="session-list">
        {sessions.map((session) => (
          <div key={session.id} className="session-item">
            <div>
              <strong>{session.id}</strong>
              <p>Inicio: {new Date(session.started_at).toLocaleString()}</p>
            </div>
            <button type="button" className="ghost-button" onClick={() => onEndSession(session.id)}>
              Cerrar sesión
            </button>
          </div>
        ))}
        {!sessions.length ? <p className="empty-state">Sin sesiones activas.</p> : null}
      </div>
    </article>
  )
}
