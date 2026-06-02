export default function RecommendationsPanel({ competences }) {
  const visibleCompetences = competences.slice(0, 3)

  return (
    <section className="student-panel" id="ejercicios">
      <div className="panel-heading compact-heading">
        <div>
          <p className="panel-kicker">PNL_EXERCISE_RECOMMENDATIONS</p>
          <h2>Ejercicios recomendados</h2>
        </div>
      </div>
      <div className="recommendation-list">
        {visibleCompetences.map((competence) => (
          <article key={competence.id}>
            <span>{competence.level}</span>
            <strong>Practicar {competence.name}</strong>
            <p>{competence.description}</p>
          </article>
        ))}
        {!visibleCompetences.length ? (
          <p className="empty-state">Agrega competencias para generar recomendaciones iniciales.</p>
        ) : null}
      </div>
    </section>
  )
}
