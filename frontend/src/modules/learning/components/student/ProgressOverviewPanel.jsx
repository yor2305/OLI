export default function ProgressOverviewPanel({ competences, progressItems, statusLabels }) {
  function competenceNameFor(progress) {
    if (progress.competence_name) return progress.competence_name
    const competence = competences.find((item) => item.id === progress.competence_id)
    return competence?.name ?? 'Competencia pendiente'
  }

  return (
    <section className="student-panel wide-panel" id="progreso">
      <div className="panel-heading compact-heading">
        <div>
          <p className="panel-kicker">PNL_LEARNING_PROGRESS_SUMMARY</p>
          <h2>Progreso por competencia</h2>
        </div>
        <span className="pill">{progressItems.length} registros</span>
      </div>
      <div className="progress-card-list">
        {progressItems.map((progress) => (
          <article className={`progress-soft-card status-${progress.status.toLowerCase()}`} key={progress.id}>
            <div>
              <strong>{competenceNameFor(progress)}</strong>
              <span>{statusLabels[progress.status] ?? progress.status}</span>
            </div>
            <small aria-label={`${progress.evidence_count} evidencias registradas`}>{progress.evidence_count} evidencias</small>
          </article>
        ))}
        {!progressItems.length ? (
          <p className="empty-state">Selecciona o crea una ruta para visualizar progreso real.</p>
        ) : null}
      </div>
    </section>
  )
}
