import { useState } from 'react'

import { useAuth } from '../../../shared/auth/AuthContext.jsx'

export default function LoginPage() {
  const { login } = useAuth()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setBusy(true)
    try {
      await login(email, password)
    } catch (err) {
      setError(err.detail ?? err.message)
    } finally {
      setBusy(false)
    }
  }

  return (
    <main className="auth-shell">
      <section className="auth-card">
        <span className="auth-brand">OLI</span>
        <h1>OpenCode Learning Intelligence</h1>
        <p className="auth-lead">Inicia sesion para ver tu ruta, practicar y registrar progreso con evidencia.</p>

        <div className="auth-helper" aria-label="Flujo de aprendizaje OLI">
          <span>Diagnostico</span>
          <span>Ruta</span>
          <span>Practica</span>
          <span>Progreso</span>
        </div>

        <form onSubmit={handleSubmit} className="auth-form">
          <label>
            Correo electronico
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="estudiante@universidad.edu"
              required
              autoFocus
            />
          </label>
          <label>
            Contrasena
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Tu contrasena"
              required
              minLength={6}
            />
          </label>
          {error ? <p className="auth-error">{error}</p> : null}
          <button type="submit" disabled={busy}>
            {busy ? 'Ingresando...' : 'Iniciar sesion'}
          </button>
        </form>
      </section>
    </main>
  )
}
