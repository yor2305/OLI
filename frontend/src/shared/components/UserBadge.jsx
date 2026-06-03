import { useAuth } from '../auth/AuthContext.jsx'

export default function UserBadge() {
  const { user, logout } = useAuth()

  return (
    <div className="mt-auto flex items-center gap-3 rounded-2xl border-t border-[var(--oli-line)] bg-white/58 px-4 py-3">
      <div className="flex min-w-0 flex-col">
        <span className="truncate text-sm font-semibold text-[var(--oli-ink)]">{user?.full_name ?? 'Usuario'}</span>
        <span className="text-xs uppercase tracking-wide text-[var(--oli-slate)]">{user?.role_code ?? ''}</span>
      </div>
      <button
        className="ml-auto shrink-0 cursor-pointer rounded-md border border-[rgba(36,87,214,0.16)] bg-transparent px-2.5 py-1 text-xs text-blue-900 transition-colors hover:bg-[rgba(36,87,214,0.08)] hover:text-blue-900"
        type="button"
        onClick={logout}
        title="Cerrar sesion"
      >
        Salir
      </button>
    </div>
  )
}
