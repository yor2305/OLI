import { useEffect, useState } from 'react'

import { appConfig } from '../../../config/env.js'
import ActiveSessionsPanel from '../components/ActiveSessionsPanel.jsx'
import LoginForm from '../components/LoginForm.jsx'
import RegisterUserForm from '../components/RegisterUserForm.jsx'
import UsersTable from '../components/UsersTable.jsx'
import {
  createUser,
  endSession,
  getActiveSessionsByUser,
  getRoles,
  getUsers,
  login,
  updateUserStatus,
} from '../services/identityApi.js'

const emptyRegisterForm = {
  full_name: '',
  email: '',
  password: '',
  role_id: '',
}

export default function IdentityDashboard() {
  const [health, setHealth] = useState({ status: 'loading', service: 'backend' })
  const [roles, setRoles] = useState([])
  const [users, setUsers] = useState([])
  const [activeSessions, setActiveSessions] = useState([])
  const [feedback, setFeedback] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [sessionOwnerId, setSessionOwnerId] = useState('')
  const [registerForm, setRegisterForm] = useState(emptyRegisterForm)
  const [loginForm, setLoginForm] = useState({ email: '', password: '' })

  useEffect(() => {
    let cancelled = false

    async function loadDashboard() {
      try {
        const [healthPayload, rolesPayload, usersPayload] = await Promise.all([
          fetch(`${appConfig.apiBaseUrl}/health`).then((response) => response.json()),
          getRoles(),
          getUsers(),
        ])

        if (!cancelled) {
          setHealth(healthPayload)
          setRoles(rolesPayload)
          setUsers(usersPayload)
          setRegisterForm((current) => ({
            ...current,
            role_id: current.role_id || rolesPayload[0]?.id || '',
          }))
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) {
          setHealth({ status: 'unavailable', service: 'backend' })
          setError(loadError.message)
        }
      } finally {
        if (!cancelled) {
          setLoading(false)
        }
      }
    }

    loadDashboard()

    return () => {
      cancelled = true
    }
  }, [])

  async function refreshUsers() {
    const nextUsers = await getUsers()
    setUsers(nextUsers)
  }

  async function refreshActiveSessions(userId) {
    const nextSessions = await getActiveSessionsByUser(userId)
    setActiveSessions(nextSessions)
    setSessionOwnerId(userId)
  }

  async function handleRegisterSubmit(event) {
    event.preventDefault()
    setFeedback('')
    setError('')

    try {
      const createdUser = await createUser(registerForm)
      await refreshUsers()
      setRegisterForm((current) => ({ ...emptyRegisterForm, role_id: current.role_id }))
      setFeedback(`Usuario creado: ${createdUser.full_name}`)
    } catch (submitError) {
      setError(submitError.message)
    }
  }

  async function handleLoginSubmit(event) {
    event.preventDefault()
    setFeedback('')
    setError('')

    try {
      const session = await login(loginForm)
      await refreshActiveSessions(session.user_id)
      setLoginForm({ email: '', password: '' })
      setFeedback(`Sesión iniciada para usuario ${session.user_id}`)
    } catch (submitError) {
      setError(submitError.message)
    }
  }

  async function handleEndSession(sessionId) {
    setFeedback('')
    setError('')

    try {
      await endSession(sessionId)
      if (sessionOwnerId) {
        await refreshActiveSessions(sessionOwnerId)
      }
      setFeedback(`Sesión finalizada: ${sessionId}`)
    } catch (submitError) {
      setError(submitError.message)
    }
  }

  async function handleUserStatusChange(userId, nextStatus) {
    setFeedback('')
    setError('')

    try {
      const updatedUser = await updateUserStatus(userId, nextStatus)
      await refreshUsers()
      setFeedback(`Estado actualizado: ${updatedUser.full_name} -> ${updatedUser.status}`)
    } catch (submitError) {
      setError(submitError.message)
    }
  }

  return (
    <main className="app-shell">
      <section className="dashboard-shell">
        <header className="hero-card">
          <p className="eyebrow">OpenCode Learning Intelligence</p>
          <h1>{appConfig.title}</h1>
          <p className="lead">
            Identity ya consume datos reales del backend: salud del servicio, catálogo de roles,
            usuarios registrados, estados y sesiones activas.
          </p>
          <div className="status-strip">
            <span>Backend: {health.service}</span>
            <strong>{health.status}</strong>
          </div>
        </header>

        {error ? <p className="alert error">{error}</p> : null}
        {feedback ? <p className="alert success">{feedback}</p> : null}

        <section className="content-grid">
          <RegisterUserForm
            form={registerForm}
            roles={roles}
            onChange={setRegisterForm}
            onSubmit={handleRegisterSubmit}
          />
          <LoginForm form={loginForm} onChange={setLoginForm} onSubmit={handleLoginSubmit} />
          <UsersTable
            loading={loading}
            roles={roles}
            users={users}
            onStatusChange={handleUserStatusChange}
          />
          <ActiveSessionsPanel
            sessions={activeSessions}
            sessionOwnerId={sessionOwnerId}
            onEndSession={handleEndSession}
          />
        </section>
      </section>
    </main>
  )
}
