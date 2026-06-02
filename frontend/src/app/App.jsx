import { AuthProvider, useAuth } from '../shared/auth/AuthContext.jsx'
import AdminDashboard from '../modules/admin/pages/AdminDashboard.jsx'
import LoginPage from '../modules/auth/pages/LoginPage.jsx'
import StudentDashboard from '../modules/learning/pages/StudentDashboard.jsx'

function AppContent() {
  const { session, loading } = useAuth()

  if (loading) return null

  if (!session) return <LoginPage />

  const params = new URLSearchParams(window.location.search)
  const view = params.get('view')

  if (view === 'admin') return <AdminDashboard />
  return <StudentDashboard />
}

export default function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  )
}
