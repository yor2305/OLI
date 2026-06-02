import { useEffect, useState } from 'react'

import { getUsers } from '../../identity/services/identityApi.js'
import LearningPathForm from '../components/LearningPathForm.jsx'
import LearningPathsPanel from '../components/LearningPathsPanel.jsx'
import LearningProgressPanel from '../components/LearningProgressPanel.jsx'
import {
  createLearningPath,
  getCompetences,
  getLearningPathsByUser,
  getLearningProgressByPath,
  updateLearningProgress,
} from '../services/learningApi.js'

const emptyPathForm = {
  title: '',
  objective: '',
  competence_ids: [],
}

export default function LearningProgressDashboard() {
  const [users, setUsers] = useState([])
  const [competences, setCompetences] = useState([])
  const [paths, setPaths] = useState([])
  const [progressItems, setProgressItems] = useState([])
  const [selectedUserId, setSelectedUserId] = useState('')
  const [selectedPathId, setSelectedPathId] = useState('')
  const [pathForm, setPathForm] = useState(emptyPathForm)
  const [loading, setLoading] = useState(true)
  const [creatingPath, setCreatingPath] = useState(false)
  const [savingProgressId, setSavingProgressId] = useState('')
  const [feedback, setFeedback] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    let cancelled = false

    async function loadInitialData() {
      try {
        const [usersPayload, competencesPayload] = await Promise.all([getUsers(), getCompetences()])

        if (!cancelled) {
          setUsers(usersPayload)
          setCompetences(competencesPayload)
          setSelectedUserId(usersPayload[0]?.id ?? '')
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) {
          setError(loadError.message)
        }
      } finally {
        if (!cancelled) {
          setLoading(false)
        }
      }
    }

    loadInitialData()

    return () => {
      cancelled = true
    }
  }, [])

  useEffect(() => {
    if (!selectedUserId) {
      setPaths([])
      setProgressItems([])
      setSelectedPathId('')
      return
    }

    let cancelled = false

    async function loadPaths() {
      setLoading(true)
      try {
        const pathsPayload = await getLearningPathsByUser(selectedUserId)
        if (!cancelled) {
          setPaths(pathsPayload)
          setSelectedPathId(pathsPayload[0]?.id ?? '')
          setProgressItems([])
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) {
          setError(loadError.message)
        }
      } finally {
        if (!cancelled) {
          setLoading(false)
        }
      }
    }

    loadPaths()

    return () => {
      cancelled = true
    }
  }, [selectedUserId])

  useEffect(() => {
    if (!selectedPathId) {
      setProgressItems([])
      return
    }

    let cancelled = false

    async function loadProgress() {
      try {
        const progressPayload = await getLearningProgressByPath(selectedPathId)
        if (!cancelled) {
          setProgressItems(progressPayload)
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) {
          setError(loadError.message)
        }
      }
    }

    loadProgress()

    return () => {
      cancelled = true
    }
  }, [selectedPathId])

  async function refreshPaths(userId, nextSelectedPathId = selectedPathId) {
    const nextPaths = await getLearningPathsByUser(userId)
    setPaths(nextPaths)
    setSelectedPathId(nextSelectedPathId || nextPaths[0]?.id || '')
  }

  async function refreshProgress(pathId) {
    const nextProgress = await getLearningProgressByPath(pathId)
    setProgressItems(nextProgress)
  }

  async function handleCreatePath(event) {
    event.preventDefault()
    setFeedback('')
    setError('')
    setCreatingPath(true)

    try {
      const createdPath = await createLearningPath({
        ...pathForm,
        user_id: selectedUserId,
      })
      setPathForm(emptyPathForm)
      await refreshPaths(selectedUserId, createdPath.id)
      setFeedback(`Ruta creada: ${createdPath.title}`)
    } catch (submitError) {
      setError(submitError.message)
    } finally {
      setCreatingPath(false)
    }
  }

  async function handleProgressChange(progress, nextStatus) {
    setFeedback('')
    setError('')
    setSavingProgressId(progress.id)

    try {
      const updated = await updateLearningProgress(progress.id, {
        status: nextStatus,
        evidence_type: 'MANUAL',
        evidence_summary: `Actualizacion manual desde PNL_LEARNING_PROGRESS: ${progress.status} -> ${nextStatus}`,
      })
      await refreshProgress(updated.path_id)
      setFeedback(`Progreso actualizado: ${updated.status}`)
    } catch (submitError) {
      setError(submitError.message)
    } finally {
      setSavingProgressId('')
    }
  }

  return (
    <section className="dashboard-shell learning-shell">
      <header className="hero-card compact-hero">
        <p className="eyebrow">Learning Domain</p>
        <h1>Progreso de aprendizaje</h1>
        <p className="lead">
          PNL_LEARNING_PROGRESS integra rutas, progreso y evidencia mínima sin mover reglas de
          transición fuera del backend.
        </p>
        <div className="status-strip">
          <span>Bounded Context: Learning</span>
          <strong>{selectedUserId ? 'Usuario seleccionado' : 'Sin usuario'}</strong>
        </div>
      </header>

      {error ? <p className="alert error">{error}</p> : null}
      {feedback ? <p className="alert success">{feedback}</p> : null}

      <section className="content-grid">
        <article className="panel-card panel-span-2">
          <div className="panel-heading">
            <div>
              <p className="panel-kicker">PNL_LEARNING_CONTEXT</p>
              <h2>Contexto de aprendizaje</h2>
            </div>
            <span className="pill">{users.length} usuarios</span>
          </div>
          <label className="field-row">
            Usuario estudiante
            <select
              className="inline-select wide-select"
              value={selectedUserId}
              onChange={(event) => setSelectedUserId(event.target.value)}
            >
              <option value="" disabled>
                Selecciona un usuario
              </option>
              {users.map((user) => (
                <option key={user.id} value={user.id}>
                  {user.full_name} - {user.email}
                </option>
              ))}
            </select>
          </label>
        </article>

        <LearningPathForm
          competences={competences}
          disabled={!selectedUserId}
          form={pathForm}
          loading={creatingPath}
          onChange={setPathForm}
          onSubmit={handleCreatePath}
        />
        <LearningPathsPanel
          loading={loading}
          paths={paths}
          selectedPathId={selectedPathId}
          onSelectPath={setSelectedPathId}
        />
        <LearningProgressPanel
          competences={competences}
          progressItems={progressItems}
          savingId={savingProgressId}
          onProgressChange={handleProgressChange}
        />
      </section>
    </section>
  )
}
