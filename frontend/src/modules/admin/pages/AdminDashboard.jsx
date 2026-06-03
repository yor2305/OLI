import { useState, useEffect } from 'react'

import { appConfig } from '../../../config/env.js'
import UserBadge from '../../../shared/components/UserBadge.jsx'
import { getRoles } from '../../identity/services/identityApi.js'
import { getCompetences } from '../../learning/services/learningApi.js'
import CreateExercisePanel from '../components/CreateExercisePanel.jsx'
import EvaluateAnswersPanel from '../components/EvaluateAnswersPanel.jsx'
import UsersPanel from '../components/UsersPanel.jsx'

export default function AdminDashboard() {
  const [health, setHealth] = useState({ status: 'loading' })
  const [competences, setCompetences] = useState([])
  const [roles, setRoles] = useState([])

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
      } catch (loadError) {
        setHealth({ status: 'unavailable' })
        console.error('AdminDashboard: error al cargar datos iniciales', loadError)
      }
    }
    load()
  }, [])

  return (
    <section className="dashboard-shell admin-shell">
      <header className="hero-card">
        <div className="admin-hero-layout">
          <div>
            <p className="eyebrow">OpenCode Learning Intelligence</p>
            <h1>Panel de Administracion</h1>
            <p className="lead">Gestion de competencias, ejercicios, evaluaciones y usuarios.</p>
          </div>
          <UserBadge />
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
