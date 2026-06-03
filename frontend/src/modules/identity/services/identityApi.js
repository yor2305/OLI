import { api } from '../../../shared/api/client.js'

export function getUsers() {
  return api('/identity/users?offset=0&limit=100')
}

export function getUser(userId) {
  return api(`/identity/users/${userId}`)
}

export function createUser(payload) {
  return api('/identity/users', { method: 'POST', body: JSON.stringify(payload) })
}

export function login(payload) {
  return api('/identity/sessions', { method: 'POST', body: JSON.stringify(payload) })
}

export function getRoles() {
  return api('/identity/roles')
}

export function getActiveSessionsByUser(userId) {
  return api(`/identity/users/${userId}/sessions/active`)
}

export function endSession(sessionId) {
  return api(`/identity/sessions/${sessionId}/end`, { method: 'POST' })
}

export function updateUserStatus(userId, status) {
  return api(`/identity/users/${userId}/status`, {
    method: 'PATCH',
    body: JSON.stringify({ status }),
  })
}
