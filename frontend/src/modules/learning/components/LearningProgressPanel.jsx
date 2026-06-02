const progressStatuses = ['NOT_STARTED', 'IN_PROGRESS', 'IN_REINFORCEMENT', 'MASTERED']

export default function LearningProgressPanel({ competences, progressItems, savingId, onProgressChange }) {
  function competenceNameFor(progress) {
    const competence = competences.find((item) => item.id === progress.competence_id)
    return competence ? `${competence.code} - ${competence.name}` : progress.competence_id
  }

  return (
    <article className="panel-card panel-span-2">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_LEARNING_PROGRESS</p>
          <h2>Progreso de aprendizaje</h2>
        </div>
        <span className="pill">{progressItems.length} registros</span>
      </div>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Competencia</th>
              <th>Estado</th>
              <th>Evidencias</th>
              <th>Actualizar</th>
            </tr>
          </thead>
          <tbody>
            {progressItems.map((progress) => (
              <tr key={progress.id}>
                <td>{competenceNameFor(progress)}</td>
                <td>{progress.status}</td>
                <td>{progress.evidence_count}</td>
                <td>
                  <select
                    aria-label={`Actualizar progreso ${progress.id}`}
                    className="inline-select"
                    disabled={savingId === progress.id}
                    value={progress.status}
                    onChange={(event) => onProgressChange(progress, event.target.value)}
                  >
                    {progressStatuses.map((status) => (
                      <option key={status} value={status}>
                        {status}
                      </option>
                    ))}
                  </select>
                </td>
              </tr>
            ))}
            {!progressItems.length ? (
              <tr>
                <td colSpan="4">Selecciona una ruta para ver su progreso.</td>
              </tr>
            ) : null}
          </tbody>
        </table>
      </div>
    </article>
  )
}
