import { appConfig } from '../../config/env.js'
import { measureApiCall } from '../observability/perf.js'

const SESSION_KEY = 'oli_session_id'

export function getStoredSessionId() {
  return localStorage.getItem(SESSION_KEY)
}

export function setStoredSessionId(sessionId) {
  if (sessionId) {
    localStorage.setItem(SESSION_KEY, sessionId)
  } else {
    localStorage.removeItem(SESSION_KEY)
  }
}

export class ApiError extends Error {
  constructor(status, detail) {
    super(detail ?? 'Error desconocido')
    this.status = status
    this.detail = detail
  }
}

const DEFAULT_TIMEOUT_MS = 15000

export async function api(path, options = {}) {
  const headers = { 'Content-Type': 'application/json' }
  const sessionId = getStoredSessionId()
  if (sessionId) {
    headers['X-Session-Id'] = sessionId
  }

  const startTime = performance.now()

  const controller = new AbortController()
  const timeoutId = setTimeout(() => controller.abort(), options.timeoutMs ?? DEFAULT_TIMEOUT_MS)
  const { timeoutMs: _timeoutMs, signal: externalSignal, ...fetchOptions } = options

  try {
    const response = await fetch(`${appConfig.apiBaseUrl}${path}`, {
      ...fetchOptions,
      headers: { ...headers, ...(options.headers ?? {}) },
      signal: externalSignal ?? controller.signal,
    })

    const payload = await response.json().catch(() => null)
    const duration = performance.now() - startTime
    measureApiCall({ endpoint: path, method: options.method ?? 'GET', duration, status: response.status })

    if (!response.ok) {
      throw new ApiError(response.status, payload?.detail ?? response.statusText)
    }

    return payload
  } catch (error) {
    const duration = performance.now() - startTime
    if (error.name !== 'AbortError') {
      measureApiCall({ endpoint: path, method: options.method ?? 'GET', duration, status: 0 })
    }
    if (error.name === 'AbortError') {
      throw new ApiError(0, 'La solicitud tardó demasiado. Intenta nuevamente.')
    }
    throw error
  } finally {
    clearTimeout(timeoutId)
  }
}
