const PERF_CONFIG = {
  enabled: typeof import.meta !== 'undefined' && import.meta.env && import.meta.env.DEV === true,
  maxEntries: 50,
  slowApiThresholdMs: 1000,
}

export function setPerfEnabled(enabled) {
  PERF_CONFIG.enabled = enabled
}

export function resetPerfMetrics() {
  apiCalls.length = 0
  pageLoads.length = 0
  renderMetrics.clear()
}

const apiCalls = []
const pageLoads = []
const renderMetrics = new Map()

function now() {
  return performance.now()
}

export function measureApiCall({ endpoint, method, duration, status }) {
  if (!PERF_CONFIG.enabled) return
  apiCalls.push({ endpoint, method, duration: Math.round(duration), status, timestamp: Date.now() })
  if (apiCalls.length > PERF_CONFIG.maxEntries) apiCalls.shift()
}

export function measurePageLoad(pageName, duration) {
  if (!PERF_CONFIG.enabled) return
  pageLoads.push({ pageName, duration: Math.round(duration), timestamp: Date.now() })
  if (pageLoads.length > PERF_CONFIG.maxEntries) pageLoads.shift()
}

export function startRenderMeasure(componentName) {
  if (!PERF_CONFIG.enabled) return () => {}
  const start = now()
  return () => {
    const duration = now() - start
    const prev = renderMetrics.get(componentName) ?? { count: 0, total: 0, max: 0 }
    renderMetrics.set(componentName, {
      count: prev.count + 1,
      total: prev.total + duration,
      max: Math.max(prev.max, duration),
    })
  }
}

export function getPerformanceSummary() {
  if (!PERF_CONFIG.enabled) return null
  const avgApiDuration = apiCalls.length > 0
    ? Math.round(apiCalls.reduce((s, c) => s + c.duration, 0) / apiCalls.length)
    : 0
  const slowCalls = apiCalls.filter((c) => c.duration > PERF_CONFIG.slowApiThresholdMs).length
  const avgPageLoad = pageLoads.length > 0
    ? Math.round(pageLoads.reduce((s, c) => s + c.duration, 0) / pageLoads.length)
    : 0

  return {
    apiCalls: { total: apiCalls.length, avgDurationMs: avgApiDuration, slowCalls },
    pageLoads: { total: pageLoads.length, avgDurationMs: avgPageLoad },
    slowThresholdMs: PERF_CONFIG.slowApiThresholdMs,
    recent: {
      api: apiCalls.slice(-10),
      pages: pageLoads.slice(-10),
    },
  }
}

if (typeof window !== 'undefined') {
  window.__OLI_PERF__ = { measureApiCall, measurePageLoad, startRenderMeasure, getPerformanceSummary, resetPerfMetrics }
}
