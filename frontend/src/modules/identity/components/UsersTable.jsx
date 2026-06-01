const userStatuses = ['ACTIVE', 'INACTIVE', 'BLOCKED']

export default function UsersTable({ loading, roles, users, onStatusChange }) {
  function roleNameFor(user) {
    return roles.find((role) => role.id === user.role_id)?.name ?? user.role_id
  }

  return (
    <article className="panel-card panel-span-2">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_IDENTITY_USERS</p>
          <h2>Usuarios registrados</h2>
        </div>
        <span className="pill">{loading ? 'Cargando' : `${users.length} usuarios`}</span>
      </div>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Email</th>
              <th>Estado</th>
              <th>Rol</th>
              <th>Acción</th>
            </tr>
          </thead>
          <tbody>
            {users.map((user) => (
              <tr key={user.id}>
                <td>{user.full_name}</td>
                <td>{user.email}</td>
                <td>{user.status}</td>
                <td>{roleNameFor(user)}</td>
                <td>
                  <select
                    aria-label={`Actualizar estado de ${user.full_name}`}
                    className="inline-select"
                    value={user.status}
                    onChange={(event) => onStatusChange(user.id, event.target.value)}
                  >
                    {userStatuses.map((status) => (
                      <option key={status} value={status}>
                        {status}
                      </option>
                    ))}
                  </select>
                </td>
              </tr>
            ))}
            {!users.length ? (
              <tr>
                <td colSpan="5">No hay usuarios registrados.</td>
              </tr>
            ) : null}
          </tbody>
        </table>
      </div>
    </article>
  )
}
