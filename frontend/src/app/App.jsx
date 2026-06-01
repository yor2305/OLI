import { useEffect, useState } from 'react'

import { appConfig } from '../config/env.js'

export default function App() {
  const [health, setHealth] = useState({ status: 'loading', service: 'frontend' })

  useEffect(() => {
    let cancelled = false

    async function loadHealth() {
      try {
        const response = await fetch(`${appConfig.apiBaseUrl}/health`)
        const payload = await response.json()

        if (!cancelled) {
          setHealth(payload)
        }
      } catch {
        if (!cancelled) {
          setHealth({ status: 'unavailable', service: 'backend' })
        }
      }
    }

    loadHealth()

    return () => {
      cancelled = true
    }
  }, [])

  return (
    <main className="app-shell">
      <section className="hero-card">
        <p className="eyebrow">OpenCode Learning Intelligence</p>
        <h1>{appConfig.title}</h1>
        <p className="lead">
          Base técnica inicial del frontend preparada para evolucionar hacia una experiencia
          adaptativa orientada al aprendizaje.
        </p>
        <div className="status-strip">
          <span>Backend: {health.service}</span>
          <strong>{health.status}</strong>
        </div>
      </section>
    </main>
  )
}
