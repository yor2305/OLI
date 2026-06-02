export default function FeedbackPanel({ masteredCount, reinforcementCount }) {
  return (
    <section className="student-panel feedback-panel" id="evaluacion">
      <p className="panel-kicker">PNL_PEDAGOGICAL_FEEDBACK</p>
      <h2>Feedback pedagogico</h2>
      <p>
        Mantén el ritmo: domina competencias con evidencia y vuelve a refuerzo cuando detectes
        dudas. OLI prioriza comprension progresiva sobre avance superficial.
      </p>
      <div className="feedback-strip">
        <span>{masteredCount} dominadas</span>
        <span>{reinforcementCount} en refuerzo</span>
      </div>
    </section>
  )
}
