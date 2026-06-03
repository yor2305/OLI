import { describe, it, expect, beforeEach } from 'vitest'
import { measureApiCall, measurePageLoad, startRenderMeasure, getPerformanceSummary, setPerfEnabled, resetPerfMetrics } from '../shared/observability/perf.js'

beforeEach(() => {
  setPerfEnabled(true)
  resetPerfMetrics()
})

describe('perf module', () => {
  it('almacena metricas de llamadas API', () => {
    measureApiCall({ endpoint: '/health', method: 'GET', duration: 150, status: 200 })
    const summary = getPerformanceSummary()
    expect(summary.apiCalls.total).toBe(1)
    expect(summary.recent.api[0].endpoint).toBe('/health')
  })

  it('almacena metricas de carga de pagina', () => {
    measurePageLoad('StudentDashboard', 1200)
    const summary = getPerformanceSummary()
    expect(summary.pageLoads.total).toBe(1)
    expect(summary.recent.pages[0].pageName).toBe('StudentDashboard')
  })

  it('calcula duracion promedio de API', () => {
    measureApiCall({ endpoint: '/a', duration: 100, status: 200 })
    measureApiCall({ endpoint: '/b', duration: 300, status: 200 })
    const summary = getPerformanceSummary()
    expect(summary.apiCalls.avgDurationMs).toBe(200)
  })

  it('render metric funciona y devuelve un callback', () => {
    const endMeasure = startRenderMeasure('StudentHero')
    expect(typeof endMeasure).toBe('function')
  })

  it('retorna null cuando disabled', () => {
    setPerfEnabled(false)
    const summary = getPerformanceSummary()
    expect(summary).toBeNull()
  })

  it('no recolecta metricas cuando disabled', () => {
    setPerfEnabled(false)
    measureApiCall({ endpoint: '/test', duration: 100, status: 200 })
    expect(getPerformanceSummary()).toBeNull()
  })
})
