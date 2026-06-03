import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import DiagnosticPanel from './DiagnosticPanel.jsx'

describe('DiagnosticPanel', () => {
  it('muestra estado Pendiente cuando no hay progreso', () => {
    render(<DiagnosticPanel />)
    expect(screen.getByText('Pendiente de ruta')).toBeInTheDocument()
  })

  it('muestra estado Aprendizaje activo cuando hay startedCount > 0', () => {
    render(<DiagnosticPanel startedCount={2} progressItems={[{ id: '1' }]} />)
    expect(screen.getByText('Aprendizaje activo')).toBeInTheDocument()
  })

  it('muestra estado Necesita refuerzo cuando hay reinforcementCount > 0', () => {
    render(<DiagnosticPanel reinforcementCount={1} startedCount={2} progressItems={[{ id: '1' }]} />)
    expect(screen.getByText('Necesita refuerzo')).toBeInTheDocument()
  })

  it('muestra level desde diagnosticSummary cuando existe', () => {
    render(<DiagnosticPanel diagnosticSummary={{ level: 'MASTERING' }} />)
    expect(screen.getByText('Ruta dominada')).toBeInTheDocument()
  })

  it('muestra la descripcion del resumen', () => {
    render(<DiagnosticPanel diagnosticSummary={{ level: 'ACTIVE', summary: 'Progreso positivo en la ruta' }} />)
    expect(screen.getByText('Progreso positivo en la ruta')).toBeInTheDocument()
  })

  it('muestra recommended_action cuando existe', () => {
    render(<DiagnosticPanel diagnosticSummary={{ level: 'NEEDS_REINFORCEMENT', summary: 'Refuerzo necesario', recommended_action: 'Repasar condicionales' }} />)
    expect(screen.getByText('Repasar condicionales')).toBeInTheDocument()
  })

  it('usa aria-labelledby para accesibilidad', () => {
    const { container } = render(<DiagnosticPanel />)
    const article = container.querySelector('article')
    expect(article).toHaveAttribute('aria-labelledby', 'diagnostic-title')
  })
})
