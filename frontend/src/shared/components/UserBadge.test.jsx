import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, screen, fireEvent } from '@testing-library/react'

const mockUseAuth = vi.fn()
const mockLogout = vi.fn()

vi.mock('../auth/AuthContext.jsx', () => ({
  useAuth: () => mockUseAuth(),
}))

import UserBadge from './UserBadge.jsx'

beforeEach(() => {
  vi.clearAllMocks()
})

describe('UserBadge', () => {
  it('muestra el nombre del usuario', () => {
    mockUseAuth.mockReturnValue({ user: { full_name: 'Ana Pérez', role_code: 'STUDENT' }, logout: mockLogout })
    render(<UserBadge />)
    expect(screen.getByText('Ana Pérez')).toBeInTheDocument()
  })

  it('muestra el rol del usuario', () => {
    mockUseAuth.mockReturnValue({ user: { full_name: 'Admin', role_code: 'ADMIN' }, logout: mockLogout })
    render(<UserBadge />)
    expect(screen.getByText('ADMIN')).toBeInTheDocument()
  })

  it('muestra "Usuario" por defecto si no hay nombre', () => {
    mockUseAuth.mockReturnValue({ user: { full_name: null, role_code: 'STUDENT' }, logout: mockLogout })
    render(<UserBadge />)
    expect(screen.getByText('Usuario')).toBeInTheDocument()
  })

  it('llama logout al hacer clic en Salir', () => {
    mockUseAuth.mockReturnValue({ user: { full_name: 'Test', role_code: 'STUDENT' }, logout: mockLogout })
    render(<UserBadge />)
    fireEvent.click(screen.getByText('Salir'))
    expect(mockLogout).toHaveBeenCalledTimes(1)
  })

  it('renderiza un contenedor con boton de logout', () => {
    mockUseAuth.mockReturnValue({ user: { full_name: 'Test', role_code: 'STUDENT' }, logout: mockLogout })
    const { container } = render(<UserBadge />)
    expect(container.firstElementChild).toBeTruthy()
    expect(screen.getByRole('button', { name: /salir/i })).toBeInTheDocument()
  })
})
