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
    <main className="grid min-h-screen place-items-center p-6">
      <section className="w-full max-w-[420px] rounded-[34px] border border-[var(--aei-line)] bg-white/90 p-10 shadow-[0_24px_80px_rgba(61,79,102,0.14)] max-sm:rounded-[22px]">
        <span className="mb-4 inline-block rounded-2xl bg-gradient-to-br from-[#253858] to-[#4fc4c0] px-4 py-2.5 text-lg font-extrabold tracking-wide text-white">OLI</span>
        <h1 className="m-0 mb-2.5 text-[1.6rem] text-[var(--aei-ink)]">OpenCode Learning Intelligence</h1>
        <p className="mb-7 text-[0.9rem] leading-relaxed text-[#66778c]">
          Inicia sesion para ver tu ruta, practicar y registrar progreso con evidencia.
        </p>

        <div className="mb-6 grid grid-cols-4 gap-2" aria-label="Flujo de aprendizaje OLI">
          <span className="rounded-full bg-[var(--aei-surface-soft)] px-2.5 py-2 text-center text-[0.76rem] font-[750] text-[var(--aei-muted)]">Diagnostico</span>
          <span className="rounded-full bg-[var(--aei-surface-soft)] px-2.5 py-2 text-center text-[0.76rem] font-[750] text-[var(--aei-muted)]">Ruta</span>
          <span className="rounded-full bg-[var(--aei-surface-soft)] px-2.5 py-2 text-center text-[0.76rem] font-[750] text-[var(--aei-muted)]">Practica</span>
          <span className="rounded-full bg-[var(--aei-surface-soft)] px-2.5 py-2 text-center text-[0.76rem] font-[750] text-[var(--aei-muted)]">Progreso</span>
        </div>

        <form onSubmit={handleSubmit} className="grid gap-[18px]">
          <label className="grid gap-2 text-[0.9rem] text-[#5e6d82]">
            Correo electronico
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="estudiante@universidad.edu"
              required
              autoFocus
              className="rounded-[14px] border border-[var(--aei-line)] bg-[var(--aei-surface)] p-3.5 text-inherit text-[var(--aei-ink)] shadow-[0_8px_22px_rgba(30,41,59,0.035)] transition-colors focus:border-[rgba(6,182,212,0.45)] focus:outline-none focus:ring-2 focus:ring-[rgba(6,182,212,0.18)]"
            />
          </label>
          <label className="grid gap-2 text-[0.9rem] text-[#5e6d82]">
            Contrasena
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Tu contrasena"
              required
              minLength={6}
              className="rounded-[14px] border border-[var(--aei-line)] bg-[var(--aei-surface)] p-3.5 text-inherit text-[var(--aei-ink)] shadow-[0_8px_22px_rgba(30,41,59,0.035)] transition-colors focus:border-[rgba(6,182,212,0.45)] focus:outline-none focus:ring-2 focus:ring-[rgba(6,182,212,0.18)]"
            />
          </label>
          {error ? (
            <p className="m-0 rounded-xl bg-[rgba(148,35,58,0.10)] p-3 text-center text-[0.9rem] text-[#7a1c32]">{error}</p>
          ) : null}
          <button
            type="submit"
            disabled={busy}
            className="min-h-[46px] cursor-pointer rounded-[14px] border-0 bg-gradient-to-br from-[var(--aei-blue)] to-[#0f766e] p-3.5 text-base font-extrabold text-white shadow-[0_14px_28px_rgba(30,41,59,0.14)] transition-all hover:-translate-y-px hover:shadow-[0_18px_32px_rgba(30,41,59,0.18)] disabled:cursor-not-allowed disabled:opacity-55"
          >
            {busy ? 'Ingresando...' : 'Iniciar sesion'}
          </button>
        </form>
      </section>

      <aside
        className="hidden min-h-[420px] max-w-[520px] items-center rounded-[34px] border border-[var(--aei-line)] bg-[linear-gradient(135deg,rgba(30,41,59,0.96),rgba(15,118,110,0.9)),radial-gradient(circle_at_top_right,rgba(6,182,212,0.28),transparent_36%)] p-8 text-[clamp(1.7rem,3vw,3rem)] font-extrabold leading-[1.12] tracking-[-0.04em] text-white shadow-[var(--aei-shadow)] min-[900px]:grid"
      >
        Diagnostica antes de aprender. Practica antes de avanzar. Evalua con evidencia real.
      </aside>
    </main>
  )
}
