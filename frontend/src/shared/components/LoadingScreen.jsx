/**
 * Indicador de carga reutilizable.
 * Centraliza el estado de carga para mantener consistencia visual.
 */
export default function LoadingScreen({ message = 'Cargando...' }) {
  return (
    <main className="loading-screen" role="status" aria-live="polite">
      <div className="loading-screen__card">
        <span className="loading-screen__spinner" aria-hidden="true" />
        <span className="loading-screen__brand">OLI</span>
        <p className="loading-screen__text">{message}</p>
      </div>
    </main>
  )
}
