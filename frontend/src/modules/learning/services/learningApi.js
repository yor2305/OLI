import { api } from '../../../shared/api/client.js'

export function getCompetences() {
  return api('/learning/competences?offset=0&limit=100&active_only=true')
}

export function createCompetence(payload) {
  return api('/learning/competences', { method: 'POST', body: JSON.stringify(payload) })
}

export function getLearningPathsByUser(userId) {
  return api(`/learning/users/${userId}/paths`)
}

export function getLearningDiagnosticSummary(userId) {
  return api(`/learning/users/${userId}/diagnostic-summary`)
}

export function getLearningNextStepRecommendation(userId) {
  return api(`/learning/users/${userId}/next-step-recommendation`)
}

export function createLearningPath(payload) {
  return api('/learning/paths', { method: 'POST', body: JSON.stringify(payload) })
}

export function getLearningProgressByPath(pathId) {
  return api(`/learning/paths/${pathId}/progress`)
}

export function getLearningPathDetails(pathId) {
  return api(`/learning/paths/${pathId}/details`)
}

export function updateLearningProgress(progressId, payload) {
  return api(`/learning/progress/${progressId}`, {
    method: 'PATCH',
    body: JSON.stringify(payload),
  })
}
