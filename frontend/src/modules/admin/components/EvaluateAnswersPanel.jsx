import { useState, useEffect } from 'react'
import { api } from '../../../shared/api/client.js'
import { getUsers } from '../../identity/services/identityApi.js'
import { getAnswerEvaluation, getUserAnswers } from '../../assessment/services/assessmentApi.js'

export default function EvaluateAnswersPanel() {
  const [users, setUsers] = useState([])
  const [selectedUserId, setSelectedUserId] = useState('')
  const [answers, setAnswers] = useState([])
  const [evaluations, setEvaluations] = useState({})
  const [selectedAnswer, setSelectedAnswer] = useState(null)
  const [score, setScore] = useState(70)
  const [level, setLevel] = useState('IN_PROGRESS')
  const [feedbackSummary, setFeedbackSummary] = useState('')
  const [message, setMessage] = useState('')
  const [messageType, setMessageType] = useState('success')
  const [busy, setBusy] = useState(false)

  useEffect(() => {
    getUsers()
      .then(setUsers)
      .catch((loadError) => console.error('EvaluateAnswersPanel: error al cargar usuarios', loadError))
  }, [])

  useEffect(() => {
    if (!selectedUserId) { setAnswers([]); return }
    getUserAnswers(selectedUserId).then((payload) => {
      setAnswers(payload)
      const evalPromises = payload
        .filter((a) => a.status === 'EVALUATED')
        .map(async (a) => {
          try {
            const ev = await getAnswerEvaluation(a.id)
            return { answerId: a.id, evaluation: ev }
          } catch (evalError) {
            console.error('EvaluateAnswersPanel: error al cargar evaluacion', evalError)
            return null
          }
        })
      Promise.all(evalPromises).then((results) => {
        const map = {}
        for (const r of results) {
          if (r) map[r.answerId] = r.evaluation
        }
        setEvaluations(map)
      })
    }).catch((loadError) => console.error('EvaluateAnswersPanel: error al cargar respuestas', loadError))
  }, [selectedUserId])

  useEffect(() => {
    if (!selectedAnswer) return
    const existing = evaluations[selectedAnswer.id]
    if (existing) {
      setScore(existing.score)
      setLevel(existing.level)
      setFeedbackSummary(existing.feedback_summary)
    } else {
      setScore(70)
      setLevel('IN_PROGRESS')
      setFeedbackSummary('')
    }
  }, [selectedAnswer, evaluations])

  async function handleEvaluate(event) {
    event.preventDefault()
    if (!selectedAnswer) return
    setMessage('')
    setBusy(true)
    try {
      const result = await api('/assessment/evaluations', {
        method: 'POST',
        body: JSON.stringify({
          answer_id: selectedAnswer.id,
          score,
          level,
          feedback_summary: feedbackSummary.trim(),
        }),
      })
      setEvaluations((prev) => ({ ...prev, [selectedAnswer.id]: result }))
      setMessage('Evaluacion guardada')
      setMessageType('success')
    } catch (err) {
      setMessage(err.detail ?? err.message)
      setMessageType('error')
    } finally {
      setBusy(false)
    }
  }

  const pendingAnswers = answers.filter((a) => a.status === 'SUBMITTED')

  return (
    <article className="panel-card panel-span-2">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_ADMIN_EVALUATE</p>
          <h2>Evaluar respuestas</h2>
        </div>
        <span className="pill">{pendingAnswers.length} pendientes</span>
      </div>

      <label className="field-row" style={{ marginBottom: 16 }}>
        Estudiante
        <select
          className="wide-select"
          value={selectedUserId}
          onChange={(e) => { setSelectedUserId(e.target.value); setSelectedAnswer(null) }}
        >
          <option value="">Seleccionar...</option>
          {users.map((u) => (
            <option key={u.id} value={u.id}>{u.full_name} ({u.email})</option>
          ))}
        </select>
      </label>

      {answers.length > 0 ? (
        <div className="admin-eval-layout">
          <div className="admin-eval-list">
            {answers.map((a) => {
              const ev = evaluations[a.id]
              return (
                <button
                  key={a.id}
                  className={`admin-eval-item ${selectedAnswer?.id === a.id ? 'selected' : ''}`}
                  onClick={() => setSelectedAnswer(a)}
                >
                  <strong>Respuesta #{a.id.slice(0, 8)}</strong>
                  <span>{a.status === 'EVALUATED' ? `Evaluado: ${ev?.score ?? '?'}/100` : 'Pendiente'}</span>
                </button>
              )
            })}
          </div>

          {selectedAnswer ? (
            <form onSubmit={handleEvaluate} className="admin-eval-form">
              <p className="admin-eval-quote">{selectedAnswer.answer_text}</p>
              <label>
                Puntaje (0-100)
                <input type="number" min={0} max={100} value={score}
                  onChange={(e) => setScore(Number(e.target.value))} required />
              </label>
              <label>
                Nivel
                <select value={level} onChange={(e) => setLevel(e.target.value)}>
                  <option value="NEEDS_REINFORCEMENT">Requiere refuerzo</option>
                  <option value="IN_PROGRESS">En progreso</option>
                  <option value="MASTERED">Dominado</option>
                </select>
              </label>
              <label>
                Feedback
                <textarea value={feedbackSummary} onChange={(e) => setFeedbackSummary(e.target.value)}
                  minLength={10} maxLength={500} rows={3} required />
              </label>
              {message ? <p className={`alert ${messageType}`}>{message}</p> : null}
              <button type="submit" disabled={busy || selectedAnswer.status === 'EVALUATED'}>
                {busy ? 'Guardando...' : selectedAnswer.status === 'EVALUATED' ? 'Ya evaluado' : 'Evaluar'}
              </button>
            </form>
          ) : null}
        </div>
      ) : selectedUserId ? (
        <p className="panel-copy">Este estudiante no ha enviado respuestas.</p>
      ) : null}
    </article>
  )
}
