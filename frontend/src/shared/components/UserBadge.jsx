import { useAuth } from '../auth/AuthContext.jsx'

export default function UserBadge() {
  const { user, logout } = useAuth()

  return (
    <div className="user-badge">
      <div className="user-badge-info">
        <span className="user-badge-name">{user?.full_name ?? 'Usuario'}</span>
        <span className="user-badge-role">{user?.role_code ?? ''}</span>
      </div>
      <button className="ghost-button user-badge-logout" type="button" onClick={logout} title="Cerrar sesion">
        Salir
      </button>
    </div>
  )
}
