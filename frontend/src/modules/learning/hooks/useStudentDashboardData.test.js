import { describe, it, expect, vi, beforeEach } from 'vitest'
import { renderHook, waitFor } from '@testing-library/react'
import { createMockApi, createResolvedApi } from '../../../test/mocks/apiMock.js'

const mockUseAuth = vi.fn()

vi.mock('../services/learningApi.js', () => ({
  getCompetences: vi.fn(),
  getLearningPathsByUser: vi.fn(),
  getLearningDiagnosticSummary: vi.fn(),
  getLearningNextStepRecommendation: vi.fn(),
  getLearningPathDetails: vi.fn(),
}))

vi.mock('../../../shared/auth/AuthContext.jsx', () => ({
  useAuth: () => mockUseAuth(),
}))

import { useStudentDashboardData } from './useStudentDashboardData.js'
import * as learningApi from '../services/learningApi.js'

const FAKE_HEALTH = { status: 'healthy', service: 'backend' }
const FAKE_USER = { id: 'user-1', name: 'Test Student', email: 'test@oli.com', role_code: 'STUDENT' }
const FAKE_COMPETENCES = [
  { id: 'c1', name: 'Variables', level: 'BASIC' },
  { id: 'c2', name: 'Condicionales', level: 'BASIC' },
]
const FAKE_PATHS = [
  { id: 'path-1', name: 'Python Fundamentals', user_id: 'user-1' },
]
const FAKE_DIAGNOSTIC = { level: 'ACTIVE', summary: 'Progreso activo' }
const FAKE_RECOMMENDATION = { title: 'Practica variables', priority: 'HIGH', description: 'Refuerza variables' }
const FAKE_PATH_DETAILS = {
  id: 'path-1', user_id: 'user-1', name: 'Python Fundamentals',
  competences: [
    { competence_id: 'c1', competence_code: 'VAR', competence_name: 'Variables', progress_status: 'IN_PROGRESS', evidence_count: 2, sequence_order: 1 },
    { competence_id: 'c2', competence_code: 'COND', competence_name: 'Condicionales', progress_status: 'NOT_STARTED', evidence_count: 0, sequence_order: 2 },
  ],
}

beforeEach(() => {
  vi.clearAllMocks()
  globalThis.fetch = vi.fn().mockResolvedValue({
    ok: true,
    json: () => Promise.resolve(FAKE_HEALTH),
  })
  mockUseAuth.mockReturnValue({ user: FAKE_USER })
  learningApi.getCompetences.mockResolvedValue(FAKE_COMPETENCES)
  learningApi.getLearningPathsByUser.mockResolvedValue(FAKE_PATHS)
  learningApi.getLearningDiagnosticSummary.mockResolvedValue(FAKE_DIAGNOSTIC)
  learningApi.getLearningNextStepRecommendation.mockResolvedValue(FAKE_RECOMMENDATION)
  learningApi.getLearningPathDetails.mockResolvedValue(FAKE_PATH_DETAILS)
})

describe('useStudentDashboardData', () => {
  it('carga competencias y health al montarse', async () => {
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.loading).toBe(false))
    expect(learningApi.getCompetences).toHaveBeenCalledTimes(1)
    expect(result.current.competences).toEqual(FAKE_COMPETENCES)
  })

  it('carga paths, diagnostico y recomendacion cuando hay usuario', async () => {
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.paths.length).toBeGreaterThan(0))
    expect(learningApi.getLearningPathsByUser).toHaveBeenCalledWith('user-1')
    expect(learningApi.getLearningDiagnosticSummary).toHaveBeenCalledWith('user-1')
    expect(learningApi.getLearningNextStepRecommendation).toHaveBeenCalledWith('user-1')
    expect(result.current.diagnosticSummary).toEqual(FAKE_DIAGNOSTIC)
    expect(result.current.nextStepRecommendation).toEqual(FAKE_RECOMMENDATION)
  })

  it('deriva la siguiente accion desde la recomendacion', async () => {
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.nextStepRecommendation).toBeTruthy())
    expect(result.current.nextAction).toBe(FAKE_RECOMMENDATION.title)
  })

  it('deriva la siguiente accion desde diagnostico si no hay recomendacion', async () => {
    learningApi.getLearningNextStepRecommendation.mockResolvedValue(null)
    learningApi.getLearningPathsByUser.mockResolvedValue([])
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.loading).toBe(false))
    expect(result.current.nextAction).toBe('Crea o selecciona una ruta de aprendizaje')
  })

  it('deriva metrica de competencias', async () => {
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.pathDetails).toBeTruthy())
    expect(result.current.progressItems.length).toBe(2)
    expect(result.current.startedCount).toBeGreaterThanOrEqual(1)
    expect(result.current.masteredCount).toBe(0)
  })

  it('carga detalle de ruta cuando hay path seleccionado', async () => {
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.pathDetails).toBeTruthy())
    expect(learningApi.getLearningPathDetails).toHaveBeenCalledWith('path-1')
    expect(result.current.pathDetails).toEqual(FAKE_PATH_DETAILS)
  })

  it('maneja error de red sin romper la app', async () => {
    globalThis.fetch = vi.fn().mockRejectedValue(new Error('Network error'))
    learningApi.getLearningPathsByUser.mockRejectedValue(new Error('Network error'))
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.loading).toBe(false))
    expect(result.current.health.status).toBe('unavailable')
    expect(result.current.competences).toEqual([])
  })

  it('vacia paths si no hay usuario', async () => {
    mockUseAuth.mockReturnValue({ user: null })
    const { result } = renderHook(() => useStudentDashboardData())
    await waitFor(() => expect(result.current.loading).toBe(false))
    expect(result.current.paths).toEqual([])
  })
})
