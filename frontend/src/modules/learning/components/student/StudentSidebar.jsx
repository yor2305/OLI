import UserBadge from '../../../../shared/components/UserBadge.jsx'

const navItems = [
  ['Inicio', 'inicio'],
  ['Agentes', 'agentes'],
  ['Rutas', 'rutas'],
  ['Progreso', 'progreso'],
  ['Ejercicios', 'ejercicios'],
  ['Evaluacion', 'evaluacion'],
  ['Conocimiento', 'conocimiento'],
]

export default function StudentSidebar() {
  return (
    <aside className="student-sidebar" aria-label="Navegacion principal del estudiante">
      <div className="brand-mark">
        <span>OLI</span>
        <strong>Learning Intelligence</strong>
      </div>
      <nav className="student-nav" aria-label="Secciones de aprendizaje">
        {navItems.map(([label, target], index) => (
          <a className={index === 0 ? 'active' : ''} href={`#${target}`} key={target} aria-current={index === 0 ? 'page' : undefined}>
            {label}
          </a>
        ))}
      </nav>
      <UserBadge />
    </aside>
  )
}
