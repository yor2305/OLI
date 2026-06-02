import { api } from '../../../shared/api/client.js'

export function getExercises(competenceId) {
  return api(`/assessment/exercises?offset=0&limit=50&competence_id=${competenceId}&active_only=true`)
}

export function getExerciseById(exerciseId) {
  return api(`/assessment/exercises?offset=0&limit=1&active_only=false`).then(
    (list) => list.find((e) => e.id === exerciseId) ?? null
  )
}

export function createExercise(payload) {
  return api('/assessment/exercises', { method: 'POST', body: JSON.stringify(payload) })
}

export function submitAnswer(exerciseId, userId, answerText) {
  return api('/assessment/answers', {
    method: 'POST',
    body: JSON.stringify({ exercise_id: exerciseId, user_id: userId, answer_text: answerText }),
  })
}

export function getUserAnswers(userId) {
  return api(`/assessment/users/${userId}/answers`)
}

export function getAnswerEvaluation(answerId) {
  return api(`/assessment/answers/${answerId}/evaluation`)
}
