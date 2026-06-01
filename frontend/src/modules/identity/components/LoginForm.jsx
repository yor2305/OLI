export default function LoginForm({ form, onChange, onSubmit }) {
  function handleInputChange(event) {
    const { name, value } = event.target
    onChange((current) => ({ ...current, [name]: value }))
  }

  return (
    <article className="panel-card">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_IDENTITY_LOGIN</p>
          <h2>Iniciar sesión</h2>
        </div>
        <span className="pill">Flujo real</span>
      </div>
      <form className="form-stack" onSubmit={onSubmit}>
        <label>
          Email
          <input type="email" name="email" value={form.email} onChange={handleInputChange} required />
        </label>
        <label>
          Password
          <input
            type="password"
            name="password"
            value={form.password}
            onChange={handleInputChange}
            minLength={8}
            maxLength={128}
            required
          />
        </label>
        <button type="submit">Abrir sesión</button>
      </form>
    </article>
  )
}
