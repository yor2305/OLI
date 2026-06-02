import { useEffect, useState } from 'react'

import { appConfig } from '../../../config/env.js'
import { getUsers } from '../../identity/services/identityApi.js'
import AssessmentPanel from '../../assessment/components/AssessmentPanel.jsx'
import ActivePathPanel from '../components/student/ActivePathPanel.jsx'
import AgentSelectionPanel from '../components/student/AgentSelectionPanel.jsx'
import FeedbackPanel from '../components/student/FeedbackPanel.jsx'
import MetricCard from '../components/student/MetricCard.jsx'
import ProgressOverviewPanel from '../components/student/ProgressOverviewPanel.jsx'
import RecommendationsPanel from '../components/student/RecommendationsPanel.jsx'
import StudentHero from '../components/student/StudentHero.jsx'
import StudentSidebar from '../components/student/StudentSidebar.jsx'
import {
  getCompetences,
  getLearningPathsByUser,
  getLearningProgressByPath,
} from '../services/learningApi.js'

export default function StudentDashboard() {
  const [health, setHealth] = useState({ status: 'loading', service: 'backend' })
  const [users, setUsers] = useState([])
  const [competences, setCompetences] = useState([])
  const [paths, setPaths] = useState([])
  const [progressItems, setProgressItems] = useState([])
  const [selectedUserId, setSelectedUserId] = useState('')
  const [selectedPathId, setSelectedPathId] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    let cancelled = false

    async function loadInitialData() {
      try {
        const [healthPayload, usersPayload, competencesPayload] = await Promise.all([
          fetch(`${appConfig.apiBaseUrl}/health`).then((response) => response.json()),
          getUsers(),
          getCompetences(),
        ])

        if (!cancelled) {
          setHealth(healthPayload)
          setUsers(usersPayload)
          setCompetences(competencesPayload)
          setSelectedUserId(usersPayload[0]?.id ?? '')
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) {
          setHealth({ status: 'unavailable', service: 'backend' })
          setError(loadError.message)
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
      setSelectedPathId('')
      return
    }

    let cancelled = false

    async function loadPaths() {
      try {
        const pathsPayload = await getLearningPathsByUser(selectedUserId)
        if (!cancelled) {
          setPaths(pathsPayload)
          setSelectedPathId(pathsPayload[0]?.id ?? '')
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) {
          setError(loadError.message)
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

  const selectedUser = users.find((user) => user.id === selectedUserId)
  const activePath = paths.find((path) => path.id === selectedPathId)
  const masteredCount = progressItems.filter((progress) => progress.status === 'MASTERED').length
  const reinforcementCount = progressItems.filter(
    (progress) => progress.status === 'IN_REINFORCEMENT'
  ).length
  const evidenceCount = progressItems.reduce((total, progress) => total + progress.evidence_count, 0)

  return (
    <main className="student-app-shell">
      <StudentSidebar />
      <section className="student-main">
        <StudentHero
          activePath={activePath}
          selectedUser={selectedUser}
          users={users}
          onUserChange={setSelectedUserId}
        />

        {error ? <p className="alert error">{error}</p> : null}

        <section className="metric-grid" aria-label="Metricas de aprendizaje">
          <MetricCard label="Backend" value={health.status} detail={health.service} />
          <MetricCard label="Competencias" value={competences.length} detail="Catalogo Learning" />
          <MetricCard label="Dominadas" value={masteredCount} detail="Con evidencia registrada" />
          <MetricCard label="Evidencias" value={evidenceCount} detail="Historial de progreso" />
        </section>

        <section className="student-grid">
          <ActivePathPanel
            activePath={activePath}
            paths={paths}
            selectedPathId={selectedPathId}
            onPathChange={setSelectedPathId}
          />
          <AgentSelectionPanel />
          <ProgressOverviewPanel competences={competences} progressItems={progressItems} />
          <RecommendationsPanel competences={competences} />
          <FeedbackPanel masteredCount={masteredCount} reinforcementCount={reinforcementCount} />
        </section>

        <AssessmentPanel userId={selectedUserId} competences={competences} />
      </section>
    </main>
  )
}
