import { lazy, Suspense } from 'react'
import { Navigate, Route, Routes } from 'react-router-dom'

import { useAuth } from '../shared/auth/AuthContext.jsx'
import LoadingScreen from '../shared/components/LoadingScreen.jsx'

// Code splitting por ruta: cada dashboard se carga solo cuando se visita,
// evitando enviar el código de admin a estudiantes y viceversa.
const AdminDashboard = lazy(() => import('../modules/admin/pages/AdminDashboard.jsx'))
const LoginPage = lazy(() => import('../modules/auth/pages/LoginPage.jsx'))
const StudentDashboard = lazy(() => import('../modules/learning/pages/StudentDashboard.jsx'))

function RequireAuth({ children }) {
  const { session, loading } = useAuth()
  if (loading) return <LoadingScreen message="Verificando sesión..." />
  if (!session) return <Navigate to="/login" replace />
  return children
}

function RequireRole({ allowedRoles, children }) {
  const { user, loading } = useAuth()
  if (loading) return <LoadingScreen message="Verificando permisos..." />
  if (!allowedRoles.includes(user?.role_code)) return <Navigate to="/student" replace />
  return children
}

function PublicOnly({ children }) {
  const { session, loading } = useAuth()
  if (loading) return <LoadingScreen message="Verificando sesión..." />
  if (session) return <Navigate to="/student" replace />
  return children
}

export default function AppRouter() {
  return (
    <Suspense fallback={<LoadingScreen message="Cargando módulo..." />}>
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
    </Suspense>
  )
}
