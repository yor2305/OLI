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

export function getCompetences() {
  return request('/learning/competences?offset=0&limit=100&active_only=true')
}

export function getLearningPathsByUser(userId) {
  return request(`/learning/users/${userId}/paths`)
}

export function createLearningPath(payload) {
  return request('/learning/paths', {
    method: 'POST',
    body: JSON.stringify(payload),
  })
}

export function getLearningProgressByPath(pathId) {
  return request(`/learning/paths/${pathId}/progress`)
}

export function updateLearningProgress(progressId, payload) {
  return request(`/learning/progress/${progressId}`, {
    method: 'PATCH',
    body: JSON.stringify(payload),
  })
}
