import { useEffect, useState } from 'react'

import { getExercises, submitAnswer, getUserAnswers, getAnswerEvaluation } from '../services/assessmentApi.js'

const statusLabels = {
  SUBMITTED: 'Pendiente de evaluacion',
  EVALUATED: 'Evaluado',
}

const levelLabels = {
  NEEDS_REINFORCEMENT: 'Requiere refuerzo',
  IN_PROGRESS: 'En progreso',
  MASTERED: 'Dominado',
}

export default function AssessmentPanel({ userId, competences }) {
  const [competenceId, setCompetenceId] = useState('')
  const [exercises, setExercises] = useState([])
  const [selectedExercise, setSelectedExercise] = useState(null)
  const [answerText, setAnswerText] = useState('')
  const [submitting, setSubmitting] = useState(false)
  const [message, setMessage] = useState('')
  const [messageType, setMessageType] = useState('success')
  const [answers, setAnswers] = useState([])
  const [evaluationsByAnswer, setEvaluationsByAnswer] = useState({})
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (!competenceId) {
      setExercises([])
      setSelectedExercise(null)
      return
    }

    let cancelled = false

    async function load() {
      setLoading(true)
      try {
        const payload = await getExercises(competenceId)
        if (!cancelled) {
          setExercises(payload)
          setSelectedExercise(null)
          setMessage('')
        }
      } catch (err) {
        if (!cancelled) {
          setMessage(err.message)
          setMessageType('error')
        }
      } finally {
        if (!cancelled) setLoading(false)
      }
    }

    load()
    return () => { cancelled = true }
  }, [competenceId])

  useEffect(() => {
    if (!userId) {
      setAnswers([])
      setEvaluationsByAnswer({})
      return
    }

    let cancelled = false

    async function loadAnswers() {
      try {
        const payload = await getUserAnswers(userId)
        if (!cancelled) {
          setAnswers(payload)
          const evaluationPromises = payload
            .filter((a) => a.status === 'EVALUATED')
            .map(async (a) => {
              try {
                const evalResult = await getAnswerEvaluation(a.id)
                return { answerId: a.id, evaluation: evalResult }
              } catch (evalError) {
                console.error('AssessmentPanel: error al cargar evaluacion', evalError)
                return null
              }
            })
          const results = await Promise.all(evaluationPromises)
          if (!cancelled) {
            const map = {}
            for (const r of results) {
              if (r) map[r.answerId] = r.evaluation
            }
            setEvaluationsByAnswer(map)
          }
        }
      } catch (loadError) {
        console.error('AssessmentPanel: error al cargar respuestas', loadError)
      }
    }

    loadAnswers()
    return () => { cancelled = true }
  }, [userId])

  async function handleSubmitAnswer(event) {
    event.preventDefault()
    if (!selectedExercise || !answerText.trim() || !userId) return

    setSubmitting(true)
    setMessage('')

    try {
      const answer = await submitAnswer(selectedExercise.id, userId, answerText.trim())
      setAnswers((prev) => [answer, ...prev])
      setAnswerText('')
      setMessage('Respuesta enviada correctamente')
      setMessageType('success')
    } catch (err) {
      setMessage(err.message)
      setMessageType('error')
    } finally {
      setSubmitting(false)
    }
  }

  const exerciseAnswers = answers.filter((a) => a.exercise_id === selectedExercise?.id)

  return (
    <section className="student-panel wide-panel" id="evaluacion">
      <div className="panel-heading compact-heading">
        <div>
          <p className="panel-kicker">PNL_ASSESSMENT_RESULT</p>
          <h2>Evaluaciones</h2>
        </div>
        <span className="pill">{exercises.length} ejercicios</span>
      </div>

      <div className="assessment-filter">
        <label className="soft-field">
          Competencia
          <select
            value={competenceId}
            onChange={(event) => setCompetenceId(event.target.value)}
          >
            <option value="">Selecciona una competencia</option>
            {competences.map((c) => (
              <option key={c.id} value={c.id}>
                {c.name} ({c.code})
              </option>
            ))}
          </select>
        </label>
      </div>

      {loading ? (
        <p className="empty-state">Cargando ejercicios...</p>
      ) : competenceId && exercises.length === 0 ? (
        <p className="empty-state">No hay ejercicios disponibles para esta competencia.</p>
      ) : !competenceId ? (
        <p className="empty-state">Selecciona una competencia para ver los ejercicios.</p>
      ) : null}

      {exercises.length > 0 ? (
        <div className="assessment-layout">
          <div className="assessment-exercise-list" role="listbox" aria-label="Lista de ejercicios">
            {exercises.map((exercise) => (
              <button
                key={exercise.id}
                className={`assessment-exercise-item ${selectedExercise?.id === exercise.id ? 'selected' : ''}`}
                onClick={() => setSelectedExercise(exercise)}
                role="option"
                aria-selected={selectedExercise?.id === exercise.id}
              >
                <strong>{exercise.title}</strong>
                <span>
                  {exercise.difficulty} &middot; {exercise.exercise_type}
                </span>
              </button>
            ))}
          </div>

          <div className="assessment-detail" aria-live="polite">
            {selectedExercise ? (
              <>
                <h3>{selectedExercise.title}</h3>
                <p className="assessment-instructions">{selectedExercise.instructions}</p>
                <p className="assessment-meta">
                  Dificultad: <strong>{selectedExercise.difficulty}</strong>
                  {' '}&middot; Tipo: <strong>{selectedExercise.exercise_type}</strong>
                </p>

                <form onSubmit={handleSubmitAnswer} className="assessment-answer-form">
                  <label>
                    Tu respuesta
                    <textarea
                      value={answerText}
                      onChange={(e) => setAnswerText(e.target.value)}
                      placeholder="Escribe tu respuesta aqui..."
                      rows={4}
                      required
                      minLength={1}
                      maxLength={5000}
                    />
                  </label>
                  <button type="submit" disabled={submitting || !userId}>
                    {submitting ? 'Enviando...' : 'Enviar respuesta'}
                  </button>
                </form>

                {message ? (
                  <p className={`assessment-message ${messageType === 'error' ? 'error' : 'success'}`}>
                    {message}
                  </p>
                ) : null}

                {exerciseAnswers.length > 0 ? (
                  <div className="assessment-answer-history">
                    <p className="panel-kicker">Historial de respuestas</p>
                    {exerciseAnswers.map((answer) => {
                      const evaluation = evaluationsByAnswer[answer.id]
                      return (
                        <div key={answer.id} className="assessment-answer-card">
                          <div className="assessment-answer-header">
                            <span className="pill">
                              {statusLabels[answer.status] ?? answer.status}
                            </span>
                            <small>{new Date(answer.submitted_at).toLocaleString()}</small>
                          </div>
                          <p className="assessment-answer-text">{answer.answer_text}</p>
                          {evaluation ? (
                            <div className="assessment-evaluation-detail">
                              <div className="assessment-score-ring">
                                <span>{evaluation.score}</span>
                              </div>
                              <div>
                                <strong>{levelLabels[evaluation.level] ?? evaluation.level}</strong>
                                <p>{evaluation.feedback_summary}</p>
                              </div>
                            </div>
                          ) : null}
                        </div>
                      )
                    })}
                  </div>
                ) : null}
              </>
            ) : (
              <p className="empty-state">Selecciona un ejercicio para ver los detalles.</p>
            )}
          </div>
        </div>
      ) : null}
    </section>
  )
}
