const DIAGNOSTIC_LABELS = {
  NO_ROUTE: 'Sin ruta activa',
  READY_TO_START: 'Listo para iniciar',
  ACTIVE: 'Aprendizaje activo',
  NEEDS_REINFORCEMENT: 'Necesita refuerzo guiado',
  MASTERING: 'Ruta dominada',
}

export default function DiagnosticPanel({ diagnosticSummary, progressItems, startedCount, reinforcementCount }) {
  const status = diagnosticSummary?.level
    ? DIAGNOSTIC_LABELS[diagnosticSummary.level] ?? diagnosticSummary.level
    : progressItems.length === 0
    ? 'Pendiente de ruta'
    : reinforcementCount > 0
      ? 'Necesita refuerzo guiado'
      : startedCount > 0
        ? 'Aprendizaje activo'
        : 'Listo para iniciar'

  const description = diagnosticSummary?.summary ?? (progressItems.length === 0
    ? 'Selecciona una ruta para que OLI pueda ordenar tu siguiente practica.'
    : reinforcementCount > 0
      ? 'Hay competencias que conviene repasar antes de avanzar.'
      : startedCount > 0
        ? 'Ya tienes evidencia de avance. Continua practicando para dominar la ruta.'
        : 'Empieza con una competencia base y registra evidencia de practica.')

  return (
    <section className="student-panel diagnostic-panel" id="diagnostico">
      <p className="panel-kicker">PNL_DIAGNOSTIC_STATUS</p>
      <h2>Estado de aprendizaje</h2>
      <div className="diagnostic-badge">{status}</div>
      <p>{description}</p>
      {diagnosticSummary?.recommended_action ? (
        <p className="diagnostic-action">Accion recomendada: {diagnosticSummary.recommended_action}</p>
      ) : null}
    </section>
  )
}
