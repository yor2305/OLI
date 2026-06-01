export default function RegisterUserForm({ form, roles, onChange, onSubmit }) {
  function handleInputChange(event) {
    const { name, value } = event.target
    onChange((current) => ({ ...current, [name]: value }))
  }

  return (
    <article className="panel-card">
      <div className="panel-heading">
        <div>
          <p className="panel-kicker">PNL_IDENTITY_REGISTER</p>
          <h2>Registrar usuario</h2>
        </div>
        <span className="pill">{roles.length} roles</span>
      </div>
      <form className="form-stack" onSubmit={onSubmit}>
        <label>
          Nombre completo
          <input
            name="full_name"
            value={form.full_name}
            onChange={handleInputChange}
            minLength={3}
            maxLength={150}
            required
          />
        </label>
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
        <label>
          Rol
          <select name="role_id" value={form.role_id} onChange={handleInputChange} required>
            <option value="" disabled>
              Selecciona un rol
            </option>
            {roles.map((role) => (
              <option key={role.id} value={role.id}>
                {role.name}
              </option>
            ))}
          </select>
        </label>
        <button type="submit">Crear usuario</button>
      </form>
    </article>
  )
}
