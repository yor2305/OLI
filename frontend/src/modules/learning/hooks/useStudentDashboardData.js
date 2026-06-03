import { useEffect, useMemo, useState } from 'react'

import { appConfig } from '../../../config/env.js'
import { useAuth } from '../../../shared/auth/AuthContext.jsx'
import {
  getCompetences,
  getLearningDiagnosticSummary,
  getLearningPathDetails,
  getLearningNextStepRecommendation,
  getLearningPathsByUser,
} from '../services/learningApi.js'

const STATUS_LABELS = {
  NOT_STARTED: 'No iniciado',
  IN_PROGRESS: 'En progreso',
  IN_REINFORCEMENT: 'En refuerzo',
  MASTERED: 'Dominado',
}

export function useStudentDashboardData() {
  const { user } = useAuth()
  const [health, setHealth] = useState({ status: 'loading', service: 'backend' })
  const [competences, setCompetences] = useState([])
  const [diagnosticSummary, setDiagnosticSummary] = useState(null)
  const [nextStepRecommendation, setNextStepRecommendation] = useState(null)
  const [pathDetails, setPathDetails] = useState(null)
  const [paths, setPaths] = useState([])
  const [progressItems, setProgressItems] = useState([])
  const [selectedPathId, setSelectedPathId] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  const selectedUserId = user?.id ?? ''

  useEffect(() => {
    let cancelled = false

    async function loadInitialData() {
      setLoading(true)
      try {
        const [healthPayload, competencesPayload] = await Promise.all([
          fetch(`${appConfig.apiBaseUrl}/health`).then((response) => response.json()),
          getCompetences(),
        ])

        if (!cancelled) {
          setHealth(healthPayload)
          setCompetences(competencesPayload)
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) {
          setHealth({ status: 'unavailable', service: 'backend' })
          setError(loadError.message)
        }
      } finally {
        if (!cancelled) setLoading(false)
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
      setDiagnosticSummary(null)
      setNextStepRecommendation(null)
      return
    }

    let cancelled = false

    async function loadPaths() {
      try {
        const [pathsPayload, diagnosticPayload, recommendationPayload] = await Promise.all([
          getLearningPathsByUser(selectedUserId),
          getLearningDiagnosticSummary(selectedUserId),
          getLearningNextStepRecommendation(selectedUserId),
        ])
        if (!cancelled) {
          setPaths(pathsPayload)
          setDiagnosticSummary(diagnosticPayload)
          setNextStepRecommendation(recommendationPayload)
          setSelectedPathId(pathsPayload[0]?.id ?? '')
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) setError(loadError.message)
      }
    }

    loadPaths()

    return () => {
      cancelled = true
    }
  }, [selectedUserId])

  useEffect(() => {
    if (!selectedPathId) {
      setPathDetails(null)
      setProgressItems([])
      return
    }

    let cancelled = false

    async function loadProgress() {
      try {
        const detailsPayload = await getLearningPathDetails(selectedPathId)
        if (!cancelled) {
          setPathDetails(detailsPayload)
          setProgressItems(detailsPayload.competences.map((item) => ({
            id: item.progress_id ?? `${detailsPayload.id}-${item.competence_id}`,
            user_id: detailsPayload.user_id,
            path_id: detailsPayload.id,
            competence_id: item.competence_id,
            competence_code: item.competence_code,
            competence_name: item.competence_name,
            competence_description: item.competence_description,
            sequence_order: item.sequence_order,
            status: item.progress_status ?? 'NOT_STARTED',
            evidence_count: item.evidence_count,
          })))
          setError('')
        }
      } catch (loadError) {
        if (!cancelled) setError(loadError.message)
      }
    }

    loadProgress()

    return () => {
      cancelled = true
    }
  }, [selectedPathId])

  const derived = useMemo(() => {
    const selectedUser = user
    const activePath = paths.find((path) => path.id === selectedPathId)
    const masteredCount = progressItems.filter((progress) => progress.status === 'MASTERED').length
    const reinforcementCount = progressItems.filter(
      (progress) => progress.status === 'IN_REINFORCEMENT'
    ).length
    const startedCount = progressItems.filter((progress) => progress.status !== 'NOT_STARTED').length
    const evidenceCount = progressItems.reduce((total, progress) => total + progress.evidence_count, 0)
    const completionRate = progressItems.length
      ? Math.round((masteredCount / progressItems.length) * 100)
      : 0
    const nextProgress = progressItems.find((progress) => progress.status === 'IN_REINFORCEMENT')
      ?? progressItems.find((progress) => progress.status === 'IN_PROGRESS')
      ?? progressItems.find((progress) => progress.status === 'NOT_STARTED')

    const nextCompetence = competences.find((item) => item.id === nextProgress?.competence_id)
    const nextAction = nextStepRecommendation?.title
      ?? diagnosticSummary?.recommended_action
      ?? (nextCompetence
      ? `Practica ${nextCompetence.name}`
      : activePath
        ? 'Selecciona un ejercicio de tu ruta'
        : 'Crea o selecciona una ruta de aprendizaje')

    return {
      activePath,
      completionRate,
      evidenceCount,
      masteredCount,
      nextAction,
      nextCompetence,
      nextStepRecommendation,
      nextProgress,
      pathDetails,
      reinforcementCount,
      selectedUser,
      startedCount,
      statusLabels: STATUS_LABELS,
    }
  }, [competences, diagnosticSummary, nextStepRecommendation, pathDetails, paths, progressItems, selectedPathId, user])

  return {
    ...derived,
    competences,
    diagnosticSummary,
    error,
    health,
    loading,
    paths,
    pathDetails,
    progressItems,
    selectedPathId,
    selectedUserId,
    setSelectedPathId,
    users: user ? [user] : [],
  }
}
