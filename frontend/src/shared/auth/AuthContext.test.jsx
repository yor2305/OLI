import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, renderHook, waitFor, act } from '@testing-library/react'

vi.mock('../../modules/identity/services/identityApi.js', () => ({
  login: vi.fn(),
  endSession: vi.fn(),
  getUser: vi.fn(),
  getRoles: vi.fn(),
}))

import { AuthProvider, useAuth } from './AuthContext.jsx'
import * as identityApi from '../../modules/identity/services/identityApi.js'

function renderAuthHook() {
  return renderHook(() => useAuth(), {
    wrapper: ({ children }) => <AuthProvider>{children}</AuthProvider>,
  })
}

beforeEach(() => {
  vi.clearAllMocks()
  localStorage.clear()
})

describe('AuthContext', () => {
  it('inicia sin session y sin usuario', async () => {
    const { result } = renderAuthHook()
    await waitFor(() => expect(result.current.loading).toBe(false))
    expect(result.current.session).toBeNull()
    expect(result.current.user).toBeNull()
  })

  it('restaura sesion almacenada al montar', async () => {
    localStorage.setItem('oli_session_id', 'session-123')
    identityApi.getUser.mockResolvedValue({ id: 'u1', name: 'Test', role_id: 1 })
    identityApi.getRoles.mockResolvedValue([{ id: 1, code: 'STUDENT' }])

    vi.spyOn(globalThis, 'fetch').mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ id: 'u1' }),
    })

    const { result } = renderAuthHook()
    await waitFor(() => expect(result.current.loading).toBe(false))
    expect(result.current.session).toEqual({ id: 'session-123' })
    expect(result.current.user.name).toBe('Test')
    vi.restoreAllMocks()
  })

  it('limpia sesion si el perfil falla al restaurar', async () => {
    localStorage.setItem('oli_session_id', 'session-bad')
    vi.spyOn(globalThis, 'fetch').mockRejectedValue(new Error('No autorizado'))

    const { result } = renderAuthHook()
    await waitFor(() => expect(result.current.loading).toBe(false))
    expect(result.current.session).toBeNull()
    expect(result.current.user).toBeNull()
    expect(localStorage.getItem('oli_session_id')).toBeNull()
    vi.restoreAllMocks()
  })

  it('hace login y carga el perfil del usuario', async () => {
    identityApi.login.mockResolvedValue({ id: 'session-new', user_id: 'u1' })
    identityApi.getUser.mockResolvedValue({ id: 'u1', name: 'Nuevo Usuario', role_id: 2 })
    identityApi.getRoles.mockResolvedValue([{ id: 1, code: 'STUDENT' }, { id: 2, code: 'TEACHER' }])

    const { result } = renderAuthHook()
    await waitFor(() => expect(result.current.loading).toBe(false))

    await act(async () => {
      await result.current.login('test@oli.com', 'password')
    })

    expect(identityApi.login).toHaveBeenCalledWith({ email: 'test@oli.com', password: 'password' })
    expect(result.current.session).toEqual({ id: 'session-new', user_id: 'u1' })
    expect(result.current.user.name).toBe('Nuevo Usuario')
    expect(result.current.user.role_code).toBe('TEACHER')
  })

  it('hace logout y limpia sesion', async () => {
    identityApi.endSession.mockResolvedValue({})
    identityApi.login.mockResolvedValue({ id: 'session-new', user_id: 'u1' })
    identityApi.getUser.mockResolvedValue({ id: 'u1', name: 'Test', role_id: 1 })
    identityApi.getRoles.mockResolvedValue([{ id: 1, code: 'STUDENT' }])

    const { result } = renderAuthHook()
    await waitFor(() => expect(result.current.loading).toBe(false))

    await act(async () => {
      await result.current.login('test@oli.com', 'password')
    })
    expect(result.current.session).toBeTruthy()

    act(() => result.current.logout())
    expect(result.current.session).toBeNull()
    expect(result.current.user).toBeNull()
    expect(identityApi.endSession).toHaveBeenCalled()
  })
})
