import { BrowserRouter } from 'react-router-dom'

import AppRouter from '../routes/AppRouter.jsx'
import { AuthProvider } from '../shared/auth/AuthContext.jsx'
import ErrorBoundary from '../shared/components/ErrorBoundary.jsx'

export default function App() {
  return (
    <ErrorBoundary>
      <AuthProvider>
        <BrowserRouter>
          <AppRouter />
        </BrowserRouter>
      </AuthProvider>
    </ErrorBoundary>
  )
}
