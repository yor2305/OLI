import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import NextStepPanel from './NextStepPanel.jsx'

describe('NextStepPanel', () => {
  it('muestra la accion por defecto', () => {
    render(<NextStepPanel />)
    expect(screen.getByText('Continúa tu aprendizaje')).toBeInTheDocument()
  })

  it('muestra nextAction cuando se proporciona', () => {
    render(<NextStepPanel nextAction="Practica bucles" />)
    expect(screen.getByText('Practica bucles')).toBeInTheDocument()
  })

  it('muestra el porcentaje de avance', () => {
    render(<NextStepPanel completionRate={75} />)
    expect(screen.getByText('75%')).toBeInTheDocument()
  })

  it('muestra la descripcion de la recomendacion', () => {
    render(<NextStepPanel recommendation={{ description: 'Debes reforzar condicionales' }} />)
    expect(screen.getByText('Debes reforzar condicionales')).toBeInTheDocument()
  })

  it('muestra la prioridad HIGH como warning', () => {
    render(<NextStepPanel recommendation={{ priority: 'HIGH' }} />)
    expect(screen.getByText('Prioridad Alta')).toBeInTheDocument()
  })

  it('muestra la prioridad MEDIUM como info', () => {
    render(<NextStepPanel recommendation={{ priority: 'MEDIUM' }} />)
    expect(screen.getByText('Prioridad Media')).toBeInTheDocument()
  })

  it('muestra la prioridad LOW como neutral', () => {
    render(<NextStepPanel recommendation={{ priority: 'LOW' }} />)
    expect(screen.getByText('Prioridad Baja')).toBeInTheDocument()
  })

  it('muestra el reason cuando existe', () => {
    render(<NextStepPanel recommendation={{ reason: 'Por bajo desempeño en evaluación' }} />)
    expect(screen.getByText('Por bajo desempeño en evaluación')).toBeInTheDocument()
  })

  it('muestra descripcion de nextCompetence sin recomendacion', () => {
    render(<NextStepPanel nextCompetence={{ description: 'Comprender variables y tipos' }} />)
    expect(screen.getByText('Comprender variables y tipos')).toBeInTheDocument()
  })

  it('usa aria-labelledby para accesibilidad', () => {
    const { container } = render(<NextStepPanel />)
    const article = container.querySelector('article')
    expect(article).toHaveAttribute('aria-labelledby', 'next-step-title')
  })
})
