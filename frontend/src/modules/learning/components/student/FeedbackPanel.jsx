export default function FeedbackPanel({ masteredCount, nextAction, reinforcementCount }) {
  return (
    <section className="student-panel feedback-panel" id="feedback">
      <p className="panel-kicker">PNL_PEDAGOGICAL_FEEDBACK</p>
      <h2>Feedback pedagogico</h2>
      <p>
        Mantén el ritmo: domina competencias con evidencia y vuelve a refuerzo cuando detectes
        dudas. Tu siguiente accion sugerida es: <strong>{nextAction}</strong>.
      </p>
      <div className="feedback-strip">
        <span>{masteredCount} dominadas</span>
        <span>{reinforcementCount} en refuerzo</span>
      </div>
    </section>
  )
}
