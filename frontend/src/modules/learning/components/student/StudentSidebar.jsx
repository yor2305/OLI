const navItems = ['Inicio', 'Agentes', 'Rutas', 'Progreso', 'Ejercicios', 'Evaluacion', 'Conocimiento']

export default function StudentSidebar() {
  return (
    <aside className="student-sidebar" aria-label="Navegacion principal del estudiante">
      <div className="brand-mark">
        <span>OLI</span>
        <strong>Learning Intelligence</strong>
      </div>
      <nav className="student-nav">
        {navItems.map((item, index) => (
          <a className={index === 0 ? 'active' : ''} href={`#${item.toLowerCase()}`} key={item}>
            {item}
          </a>
        ))}
      </nav>
      <div className="sidebar-note">
        <span>Proximo hito</span>
        <strong>Autorizar endpoints sensibles</strong>
      </div>
    </aside>
  )
}
