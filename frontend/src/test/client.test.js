import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'

import { ApiError, api } from '../shared/api/client.js'

describe('api client', () => {
  beforeEach(() => {
    localStorage.clear()
    vi.restoreAllMocks()
  })

  afterEach(() => {
    vi.restoreAllMocks()
  })

  it('retorna el payload cuando la respuesta es exitosa', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({ status: 'ok' }),
    }))

    const result = await api('/health')
    expect(result).toEqual({ status: 'ok' })
  })

  it('lanza ApiError con el detalle del backend en respuestas de error', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({
      ok: false,
      status: 403,
      statusText: 'Forbidden',
      json: () => Promise.resolve({ detail: 'Sin permiso' }),
    }))

    await expect(api('/identity/users')).rejects.toMatchObject({
      status: 403,
      detail: 'Sin permiso',
    })
  })

  it('adjunta el header X-Session-Id cuando hay sesión almacenada', async () => {
    localStorage.setItem('oli_session_id', 'session-123')
    const fetchMock = vi.fn().mockResolvedValue({
      ok: true,
      json: () => Promise.resolve({}),
    })
    vi.stubGlobal('fetch', fetchMock)

    await api('/identity/users/me')

    const [, options] = fetchMock.mock.calls[0]
    expect(options.headers['X-Session-Id']).toBe('session-123')
  })

  it('convierte AbortError en ApiError de timeout', async () => {
    vi.stubGlobal('fetch', vi.fn().mockImplementation(() => {
      const error = new Error('aborted')
      error.name = 'AbortError'
      return Promise.reject(error)
    }))

    await expect(api('/health')).rejects.toBeInstanceOf(ApiError)
    await expect(api('/health')).rejects.toMatchObject({ status: 0 })
  })
})
