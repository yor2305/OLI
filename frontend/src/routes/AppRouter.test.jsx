import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'

const mockUseAuth = vi.fn()

vi.mock('../shared/auth/AuthContext.jsx', () => ({
  useAuth: () => mockUseAuth(),
}))

vi.mock('../modules/admin/pages/AdminDashboard.jsx', () => ({
  __esModule: true,
  default: () => <div data-testid="admin-dashboard">Admin Dashboard</div>,
}))

vi.mock('../modules/auth/pages/LoginPage.jsx', () => ({
  __esModule: true,
  default: () => <div data-testid="login-page">Login Page</div>,
}))

vi.mock('../modules/learning/pages/StudentDashboard.jsx', () => ({
  __esModule: true,
  default: () => <div data-testid="student-dashboard">Student Dashboard</div>,
}))

import AppRouter from './AppRouter.jsx'

function renderRouter(initialRoute = '/') {
  return render(
    <MemoryRouter initialEntries={[initialRoute]}>
      <AppRouter />
    </MemoryRouter>,
  )
}

beforeEach(() => {
  vi.clearAllMocks()
})

describe('AppRouter', () => {
  it('redirige a login si no hay sesion', async () => {
    mockUseAuth.mockReturnValue({ session: null, user: null, loading: false })
    renderRouter('/student')
    await waitFor(() => {
      expect(screen.getByTestId('login-page')).toBeInTheDocument()
    })
  })

  it('renderiza dashboard de estudiante cuando esta autenticado', async () => {
    mockUseAuth.mockReturnValue({
      session: { id: 'session-1' },
      user: { id: 'u1', role_code: 'STUDENT' },
      loading: false,
    })
    renderRouter('/student')
    await waitFor(() => {
      expect(screen.getByTestId('student-dashboard')).toBeInTheDocument()
    })
  })

  it('redirige a estudiante si no tiene rol admin y visita /admin', async () => {
    mockUseAuth.mockReturnValue({
      session: { id: 'session-1' },
      user: { id: 'u1', role_code: 'STUDENT' },
      loading: false,
    })
    renderRouter('/admin')
    await waitFor(() => {
      expect(screen.getByTestId('student-dashboard')).toBeInTheDocument()
    })
  })

  it('renderiza admin cuando tiene rol ADMIN', async () => {
    mockUseAuth.mockReturnValue({
      session: { id: 'session-1' },
      user: { id: 'u1', role_code: 'ADMIN' },
      loading: false,
    })
    renderRouter('/admin')
    await waitFor(() => {
      expect(screen.getByTestId('admin-dashboard')).toBeInTheDocument()
    })
  })

  it('renderiza admin cuando tiene rol TEACHER', async () => {
    mockUseAuth.mockReturnValue({
      session: { id: 'session-1' },
      user: { id: 'u1', role_code: 'TEACHER' },
      loading: false,
    })
    renderRouter('/admin')
    await waitFor(() => {
      expect(screen.getByTestId('admin-dashboard')).toBeInTheDocument()
    })
  })

  it('redirige a estudiante desde login si ya esta autenticado', async () => {
    mockUseAuth.mockReturnValue({
      session: { id: 'session-1' },
      user: { id: 'u1', role_code: 'STUDENT' },
      loading: false,
    })
    renderRouter('/login')
    await waitFor(() => {
      expect(screen.getByTestId('student-dashboard')).toBeInTheDocument()
    })
  })

  it('muestra loading mientras verifica sesion', () => {
    mockUseAuth.mockReturnValue({ session: null, user: null, loading: true })
    renderRouter('/student')
    expect(screen.getByText(/Verificando sesión/)).toBeInTheDocument()
  })

  it('redirige de / a /student', async () => {
    mockUseAuth.mockReturnValue({
      session: { id: 'session-1' },
      user: { id: 'u1', role_code: 'STUDENT' },
      loading: false,
    })
    renderRouter('/')
    await waitFor(() => {
      expect(screen.getByTestId('student-dashboard')).toBeInTheDocument()
    })
  })

  it('redirige rutas desconocidas a /student', async () => {
    mockUseAuth.mockReturnValue({
      session: { id: 'session-1' },
      user: { id: 'u1', role_code: 'STUDENT' },
      loading: false,
    })
    renderRouter('/ruta-inexistente')
    await waitFor(() => {
      expect(screen.getByTestId('student-dashboard')).toBeInTheDocument()
    })
  })
})
