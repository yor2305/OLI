import { memo } from 'react'

// Componente presentacional puro: solo recibe primitivos.
// memo evita re-render cuando el dashboard padre actualiza estado no relacionado.
function MetricCard({ label, value, detail }) {
  return (
    <article className="metric-card">
      <span>{label}</span>
      <strong>{value}</strong>
      <p>{detail}</p>
    </article>
  )
}

export default memo(MetricCard)
