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

export function getExercises(competenceId) {
  return request(`/assessment/exercises?offset=0&limit=50&competence_id=${competenceId}&active_only=true`)
}

export function submitAnswer(exerciseId, userId, answerText) {
  return request('/assessment/answers', {
    method: 'POST',
    body: JSON.stringify({ exercise_id: exerciseId, user_id: userId, answer_text: answerText }),
  })
}

export function getUserAnswers(userId) {
  return request(`/assessment/users/${userId}/answers`)
}

export function getAnswerEvaluation(answerId) {
  return request(`/assessment/answers/${answerId}/evaluation`)
}
