const PRIORITY_LABELS = {
  HIGH: 'Prioridad alta',
  MEDIUM: 'Prioridad media',
  LOW: 'Prioridad baja',
}

export default function NextStepPanel({ nextAction, nextCompetence, completionRate, recommendation }) {
  return (
    <section className="next-step-card" aria-labelledby="next-step-title">
      <div>
        <p className="panel-kicker">Siguiente paso</p>
        <h2 id="next-step-title">{nextAction}</h2>
        <p>
          {recommendation?.description
            ?? (nextCompetence
              ? nextCompetence.description
              : 'OLI te orienta paso a paso: primero ruta, luego practica, evidencia y evaluacion.')}
        </p>
        {recommendation?.reason ? <p className="next-step-reason">{recommendation.reason}</p> : null}
      </div>
      <div className="next-step-progress" aria-label={`Avance global ${completionRate}%`}>
        <span>{completionRate}%</span>
        <small>{PRIORITY_LABELS[recommendation?.priority] ?? 'avance de ruta'}</small>
      </div>
    </section>
  )
}
