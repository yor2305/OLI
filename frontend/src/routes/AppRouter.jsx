import { Navigate, Route, Routes } from 'react-router-dom'

import AdminDashboard from '../modules/admin/pages/AdminDashboard.jsx'
import LoginPage from '../modules/auth/pages/LoginPage.jsx'
import StudentDashboard from '../modules/learning/pages/StudentDashboard.jsx'
import { useAuth } from '../shared/auth/AuthContext.jsx'

function LoadingScreen() {
  return (
    <main className="auth-shell">
      <section className="auth-card" style={{ textAlign: 'center', padding: '3rem 2rem' }}>
        <span className="auth-brand">OLI</span>
        <p style={{ marginTop: '1rem', opacity: 0.7 }}>Verificando sesion...</p>
      </section>
    </main>
  )
}

function RequireAuth({ children }) {
  const { session, loading } = useAuth()
  if (loading) return <LoadingScreen />
  if (!session) return <Navigate to="/login" replace />
  return children
}

function RequireRole({ allowedRoles, children }) {
  const { user, loading } = useAuth()
  if (loading) return <LoadingScreen />
  if (!allowedRoles.includes(user?.role_code)) return <Navigate to="/student" replace />
  return children
}

function PublicOnly({ children }) {
  const { session, loading } = useAuth()
  if (loading) return <LoadingScreen />
  if (session) return <Navigate to="/student" replace />
  return children
}

export default function AppRouter() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/student" replace />} />
      <Route path="/login" element={<PublicOnly><LoginPage /></PublicOnly>} />
      <Route path="/student" element={<RequireAuth><StudentDashboard /></RequireAuth>} />
      <Route
        path="/admin"
        element={(
          <RequireAuth>
            <RequireRole allowedRoles={['ADMIN', 'TEACHER']}>
              <AdminDashboard />
            </RequireRole>
          </RequireAuth>
        )}
      />
      <Route path="*" element={<Navigate to="/student" replace />} />
    </Routes>
  )
}
