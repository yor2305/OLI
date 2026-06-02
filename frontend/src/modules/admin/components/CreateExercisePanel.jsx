import { useState } from 'react'
import { createExercise } from '../../assessment/services/assessmentApi.js'

const difficultyOptions = ['BASIC', 'INTERMEDIATE', 'ADVANCED']
const typeOptions = ['CONCEPTUAL', 'PRACTICAL', 'CODE', 'CASE_STUDY', 'CHALLENGE']

export default function CreateExercisePanel({ competences }) {
  const [title, setTitle] = useState('')
  const [instructions, setInstructions] = useState('')
  const [competenceId, setCompetenceId] = useState('')
  const [difficulty, setDifficulty] = useState('BASIC')
  const [exerciseType, setExerciseType] = useState('CONCEPTUAL')
  const [message, setMessage] = useState('')
  const [messageType, setMessageType] = useState('success')
  const [busy, setBusy] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault()
    setMessage('')
    setBusy(true)
    try {
      const result = await createExercise({
        competence_id: competenceId,
        title: title.trim(),
        instructions: instructions.trim(),
        exercise_type: exerciseType,
        difficulty,
      })
      setMessage(`Ejercicio creado: ${result.title}`)
      setMessageType('success')
      setTitle('')
      setInstructions('')
    } catch (err) {
      setMessage(err.detail ?? err.message)
      setMessageType('error')
    } finally {
      setBusy(false)
    }
  }

  return (
    <article className="panel-card">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_ADMIN_EXERCISE_CREATE</p>
          <h2>Crear ejercicio</h2>
        </div>
      </div>
      <form className="form-stack" onSubmit={handleSubmit}>
        <label>
          Competencia
          <select value={competenceId} onChange={(e) => setCompetenceId(e.target.value)} required>
            <option value="">Seleccionar...</option>
            {competences.map((c) => (
              <option key={c.id} value={c.id}>{c.name} ({c.code})</option>
            ))}
          </select>
        </label>
        <label>
          Titulo
          <input value={title} onChange={(e) => setTitle(e.target.value)} required minLength={3} maxLength={150} />
        </label>
        <label>
          Instrucciones
          <textarea
            value={instructions}
            onChange={(e) => setInstructions(e.target.value)}
            required
            minLength={10}
            maxLength={2000}
            rows={4}
          />
        </label>
        <label>
          Tipo
          <select value={exerciseType} onChange={(e) => setExerciseType(e.target.value)}>
            {typeOptions.map((t) => <option key={t} value={t}>{t}</option>)}
          </select>
        </label>
        <label>
          Dificultad
          <select value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
            {difficultyOptions.map((d) => <option key={d} value={d}>{d}</option>)}
          </select>
        </label>
        {message ? <p className={`alert ${messageType}`}>{message}</p> : null}
        <button type="submit" disabled={busy}>{busy ? 'Creando...' : 'Crear ejercicio'}</button>
      </form>
    </article>
  )
}
