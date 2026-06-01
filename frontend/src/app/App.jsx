import { appConfig } from '../config/env.js'

export default function App() {
  return (
    <main className="app-shell">
      <section className="hero-card">
        <p className="eyebrow">OpenCode Learning Intelligence</p>
        <h1>{appConfig.title}</h1>
        <p className="lead">
          Base técnica inicial del frontend preparada para evolucionar hacia una experiencia
          adaptativa orientada al aprendizaje.
        </p>
      </section>
    </main>
  )
}
