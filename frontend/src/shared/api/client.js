import { appConfig } from '../../config/env.js'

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

export async function api(path, options = {}) {
  const headers = { 'Content-Type': 'application/json' }
  const sessionId = getStoredSessionId()
  if (sessionId) {
    headers['X-Session-Id'] = sessionId
  }

  const response = await fetch(`${appConfig.apiBaseUrl}${path}`, {
    headers: { ...headers, ...(options.headers ?? {}) },
    ...options,
  })

  const payload = await response.json().catch(() => null)

  if (!response.ok) {
    throw new ApiError(response.status, payload?.detail ?? response.statusText)
  }

  return payload
}
