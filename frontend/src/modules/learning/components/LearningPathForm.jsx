export default function LearningPathForm({ competences, disabled, form, loading, onChange, onSubmit }) {
  function handleInputChange(event) {
    const { name, value } = event.target
    onChange((current) => ({ ...current, [name]: value }))
  }

  function handleCompetenceChange(event) {
    const selectedIds = Array.from(event.target.selectedOptions, (option) => option.value)
    onChange((current) => ({ ...current, competence_ids: selectedIds }))
  }

  return (
    <article className="panel-card">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_LEARNING_PATH_CREATE</p>
          <h2>Crear ruta</h2>
        </div>
        <span className="pill">{competences.length} competencias</span>
      </div>
      <p className="panel-copy">
        Crea una ruta con competencias existentes. El backend inicializa el progreso y conserva las
        reglas del dominio.
      </p>
      <form className="form-stack" onSubmit={onSubmit}>
        <label>
          Título
          <input
            name="title"
            value={form.title}
            onChange={handleInputChange}
            minLength={3}
            maxLength={150}
            required
          />
        </label>
        <label>
          Objetivo
          <textarea
            name="objective"
            value={form.objective}
            onChange={handleInputChange}
            minLength={10}
            maxLength={500}
            required
          />
        </label>
        <label>
          Competencias
          <select
            multiple
            value={form.competence_ids}
            onChange={handleCompetenceChange}
            required
            size={Math.min(Math.max(competences.length, 3), 6)}
          >
            {competences.map((competence) => (
              <option key={competence.id} value={competence.id}>
                {competence.code} - {competence.name}
              </option>
            ))}
          </select>
        </label>
        <button type="submit" disabled={disabled || loading || !competences.length}>
          {loading ? 'Creando ruta...' : 'Crear ruta'}
        </button>
      </form>
    </article>
  )
}
