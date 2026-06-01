import { appConfig } from '../../../config/env.js'

async function request(path, options = {}) {
  const response = await fetch(`${appConfig.apiBaseUrl}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers ?? {}),
    },
    ...options,
  })

  if (!response.ok) {
    const payload = await response.json().catch(() => null)
    throw new Error(payload?.detail ?? 'No fue posible completar la solicitud')
  }

  return response.json()
}

export function getRoles() {
  return request('/identity/roles')
}

export function getUsers() {
  return request('/identity/users?offset=0&limit=20')
}

export function createUser(payload) {
  return request('/identity/users', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function login(payload) {
  return request('/identity/sessions', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function getActiveSessionsByUser(userId) {
  return request(`/identity/users/${userId}/sessions/active`)
}

export function endSession(sessionId) {
  return request(`/identity/sessions/${sessionId}/end`, {
    method: 'POST',
  })
}

export function updateUserStatus(userId, status) {
  return request(`/identity/users/${userId}/status`, {
    method: 'PATCH',
    body: JSON.stringify({ status }),
  })
}
