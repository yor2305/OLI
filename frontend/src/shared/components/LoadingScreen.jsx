/**
 * Indicador de carga reutilizable.
 * Centraliza el estado de carga para mantener consistencia visual.
 */
export default function LoadingScreen({ message = 'Cargando...' }) {
  return (
    <main
      className="flex min-h-screen items-center justify-center bg-[#f4f7fb] p-8"
      role="status"
      aria-live="polite"
    >
      <div className="flex max-w-[420px] flex-col items-center gap-3 rounded-[20px] border border-[rgba(45,75,110,0.1)] bg-white p-10 text-center shadow-[0_18px_50px_rgba(61,79,102,0.12)]">
        <span
          className="h-[38px] w-[38px] animate-[spin_0.8s_linear_infinite] rounded-full border-[3px] border-[rgba(37,99,235,0.2)] border-t-[#2563eb]"
          aria-hidden="true"
        />
        <span className="text-lg font-bold tracking-[0.18em] text-[#2563eb]">OLI</span>
        <p className="m-0 text-[#4b5a6b]">{message}</p>
      </div>
    </main>
  )
}
