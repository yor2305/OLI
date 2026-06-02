import { useState, useEffect } from 'react'

import { appConfig } from '../../../config/env.js'
import { api } from '../../../shared/api/client.js'
import { useAuth } from '../../../shared/auth/AuthContext.jsx'
import { getRoles, getUsers, updateUserStatus } from '../../auth/services/authApi.js'
import {
  createExercise,
  getAnswerEvaluation,
  getUserAnswers,
} from '../../assessment/services/assessmentApi.js'
import { getCompetences } from '../../learning/services/learningApi.js'

const difficultyOptions = ['BASIC', 'INTERMEDIATE', 'ADVANCED']
const typeOptions = ['CONCEPTUAL', 'PRACTICAL', 'CODE', 'CASE_STUDY', 'CHALLENGE']

function UsersPanel({ roles }) {
  const [users, setUsers] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    getUsers().then(setUsers).catch(() => {}).finally(() => setLoading(false))
  }, [])

  async function handleStatusChange(userId, nextStatus) {
    try {
      await updateUserStatus(userId, nextStatus)
      setUsers((prev) => prev.map((u) => (u.id === userId ? { ...u, status: nextStatus } : u)))
    } catch { /* ignore */ }
  }

  function roleNameFor(user) {
    return roles.find((role) => role.id === user.role_id)?.name ?? user.role_id
  }

  const userStatuses = ['ACTIVE', 'INACTIVE', 'BLOCKED']

  if (!users.length) return null

  return (
    <article className="panel-card panel-span-2">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_ADMIN_USERS</p>
          <h2>Usuarios</h2>
        </div>
        <span className="pill">{users.length} registrados</span>
      </div>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Email</th>
              <th>Estado</th>
              <th>Rol</th>
              <th>Accion</th>
            </tr>
          </thead>
          <tbody>
            {users.map((user) => (
              <tr key={user.id}>
                <td>{user.full_name}</td>
                <td>{user.email}</td>
                <td>{user.status}</td>
                <td>{roleNameFor(user)}</td>
                <td>
                  <select
                    className="inline-select"
                    aria-label={`Estado de ${user.full_name}`}
                    value={user.status}
                    onChange={(e) => handleStatusChange(user.id, e.target.value)}
                  >
                    {userStatuses.map((s) => (
                      <option key={s} value={s}>{s}</option>
                    ))}
                  </select>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </article>
  )
}

function CreateExercisePanel({ competences }) {
  const [title, setTitle] = useState('')
  const [instructions, setInstructions] = useState('')
  const [competenceId, setCompetenceId] = useState('')
  const [difficulty, setDifficulty] = useState('BASIC')
  const [exerciseType, setExerciseType] = useState('CONCEPTUAL')
  const [message, setMessage] = useState('')
  const [messageType, setMessageType] = useState('success')
  const [busy, setBusy] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault()
    setMessage('')
    setBusy(true)
    try {
      const result = await createExercise({
        competence_id: competenceId,
        title: title.trim(),
        instructions: instructions.trim(),
        exercise_type: exerciseType,
        difficulty,
      })
      setMessage(`Ejercicio creado: ${result.title}`)
      setMessageType('success')
      setTitle('')
      setInstructions('')
    } catch (err) {
      setMessage(err.detail ?? err.message)
      setMessageType('error')
    } finally {
      setBusy(false)
    }
  }

  return (
    <article className="panel-card">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_ADMIN_EXERCISE_CREATE</p>
          <h2>Crear ejercicio</h2>
        </div>
      </div>
      <form className="form-stack" onSubmit={handleSubmit}>
        <label>
          Competencia
          <select value={competenceId} onChange={(e) => setCompetenceId(e.target.value)} required>
            <option value="">Seleccionar...</option>
            {competences.map((c) => (
              <option key={c.id} value={c.id}>{c.name} ({c.code})</option>
            ))}
          </select>
        </label>
        <label>
          Titulo
          <input value={title} onChange={(e) => setTitle(e.target.value)} required minLength={3} maxLength={150} />
        </label>
        <label>
          Instrucciones
          <textarea
            value={instructions}
            onChange={(e) => setInstructions(e.target.value)}
            required
            minLength={10}
            maxLength={2000}
            rows={4}
          />
        </label>
        <label>
          Tipo
          <select value={exerciseType} onChange={(e) => setExerciseType(e.target.value)}>
            {typeOptions.map((t) => <option key={t} value={t}>{t}</option>)}
          </select>
        </label>
        <label>
          Dificultad
          <select value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
            {difficultyOptions.map((d) => <option key={d} value={d}>{d}</option>)}
          </select>
        </label>
        {message ? <p className={`alert ${messageType}`}>{message}</p> : null}
        <button type="submit" disabled={busy}>{busy ? 'Creando...' : 'Crear ejercicio'}</button>
      </form>
    </article>
  )
}

function EvaluateAnswersPanel() {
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
    getUsers().then(setUsers).catch(() => {})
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
          } catch { return null }
        })
      Promise.all(evalPromises).then((results) => {
        const map = {}
        for (const r of results) {
          if (r) map[r.answerId] = r.evaluation
        }
        setEvaluations(map)
      })
    }).catch(() => {})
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

export default function AdminDashboard() {
  const [health, setHealth] = useState({ status: 'loading' })
  const [competences, setCompetences] = useState([])
  const [roles, setRoles] = useState([])
  const { logout } = useAuth()

  useEffect(() => {
    async function load() {
      try {
        const [h, c, r] = await Promise.all([
          fetch(`${appConfig.apiBaseUrl}/health`).then((res) => res.json()),
          getCompetences(),
          getRoles(),
        ])
        setHealth(h)
        setCompetences(c)
        setRoles(r)
      } catch { /* ignore */ }
    }
    load()
  }, [])

  return (
    <section className="dashboard-shell">
      <header className="hero-card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
          <div>
            <p className="eyebrow">OpenCode Learning Intelligence</p>
            <h1>Panel de Administracion</h1>
            <p className="lead">Gestion de competencias, ejercicios, evaluaciones y usuarios.</p>
          </div>
          <button className="ghost-button" onClick={logout} style={{ flexShrink: 0 }}>
            Cerrar sesion
          </button>
        </div>
        <div className="status-strip">
          <span>Backend: {health.service ?? 'desconocido'}</span>
          <strong>{health.status}</strong>
        </div>
      </header>

      <section className="content-grid">
        <CreateExercisePanel competences={competences} />
        <article className="panel-card">
          <div className="panel-heading">
            <div>
              <p className="panel-kicker">PNL_ADMIN_COMPETENCES</p>
              <h2>Competencias</h2>
            </div>
            <span className="pill">{competences.length}</span>
          </div>
          <div className="learning-list">
            {competences.map((c) => (
              <div key={c.id} className="learning-item" style={{ cursor: 'default' }}>
                <strong>{c.name}</strong>
                <span>{c.code} &middot; {c.domain}</span>
              </div>
            ))}
          </div>
        </article>
        <EvaluateAnswersPanel />
        <UsersPanel roles={roles} />
      </section>
    </section>
  )
}
