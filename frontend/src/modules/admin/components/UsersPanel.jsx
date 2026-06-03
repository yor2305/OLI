import { useState, useEffect } from 'react'
import { getUsers, updateUserStatus } from '../../identity/services/identityApi.js'

const userStatuses = ['ACTIVE', 'INACTIVE', 'BLOCKED']

export default function UsersPanel({ roles }) {
  const [users, setUsers] = useState([])
  const [loading, setLoading] = useState(true)

  const [error, setError] = useState('')

  useEffect(() => {
    getUsers()
      .then(setUsers)
      .catch((loadError) => {
        console.error('UsersPanel: error al cargar usuarios', loadError)
        setError('No se pudieron cargar los usuarios.')
      })
      .finally(() => setLoading(false))
  }, [])

  async function handleStatusChange(userId, nextStatus) {
    const previous = users
    setUsers((prev) => prev.map((u) => (u.id === userId ? { ...u, status: nextStatus } : u)))
    try {
      await updateUserStatus(userId, nextStatus)
    } catch (updateError) {
      console.error('UsersPanel: error al actualizar estado', updateError)
      setUsers(previous)
      setError('No se pudo actualizar el estado del usuario.')
    }
  }

  function roleNameFor(user) {
    return roles.find((role) => role.id === user.role_id)?.name ?? user.role_id
  }

  if (loading) return null
  if (error && !users.length) {
    return (
      <article className="panel-card panel-span-2">
        <p className="alert error">{error}</p>
      </article>
    )
  }
  if (!users.length) return null

  return (
    <article className="panel-card panel-span-2">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_ADMIN_USERS</p>
          <h2>Usuarios</h2>
        </div>
        <span className="pill">{users.length} registrados</span>
      </div>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Email</th>
              <th>Estado</th>
              <th>Rol</th>
              <th>Accion</th>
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
                    className="inline-select"
                    aria-label={`Estado de ${user.full_name}`}
                    value={user.status}
                    onChange={(e) => handleStatusChange(user.id, e.target.value)}
                  >
                    {userStatuses.map((s) => (
                      <option key={s} value={s}>{s}</option>
                    ))}
                  </select>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </article>
  )
}
