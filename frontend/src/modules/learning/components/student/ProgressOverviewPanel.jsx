const statusLabels = {
  NOT_STARTED: 'No iniciado',
  IN_PROGRESS: 'En progreso',
  IN_REINFORCEMENT: 'En refuerzo',
  MASTERED: 'Dominado',
}

export default function ProgressOverviewPanel({ competences, progressItems }) {
  function competenceNameFor(progress) {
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
          <article className="progress-soft-card" key={progress.id}>
            <div>
              <strong>{competenceNameFor(progress)}</strong>
              <span>{statusLabels[progress.status] ?? progress.status}</span>
            </div>
            <small>{progress.evidence_count} evidencias</small>
          </article>
        ))}
        {!progressItems.length ? (
          <p className="empty-state">Selecciona o crea una ruta para visualizar progreso real.</p>
        ) : null}
      </div>
    </section>
  )
}
